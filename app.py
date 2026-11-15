"""Deep-Live-Cam — Gradio Web UI for DGX Spark.

Giao diện Web Gradio cho Deep-Live-Cam trên NVIDIA DGX Spark.
"""

import os
import sys
import types
import tempfile
import shutil
import time

# Set up Deep-Live-Cam modules / Thiết lập các mô-đun Deep-Live-Cam
os.environ.setdefault("GRADIO_SERVER_NAME", "0.0.0.0")

# Stub out desktop GUI dependencies before importing Deep-Live-Cam modules.
# The import chain: face_swapper -> modules.core -> modules.ui -> customtkinter
# We run headless with Gradio, so none of the Tkinter UI code is needed.
# Note: we must NOT stub tkinter itself — matplotlib needs the real one (or none).
# Instead we set MPLBACKEND=Agg to avoid any tkinter probing.
#
# Thay thế (stub) các phụ thuộc giao diện máy tính trước khi import mô-đun Deep-Live-Cam.
# Chuỗi import: face_swapper -> modules.core -> modules.ui -> customtkinter
# Ta chạy headless với Gradio nên không cần mã giao diện Tkinter.
# Lưu ý: KHÔNG được stub chính tkinter — matplotlib cần bản thật (hoặc không có).
# Thay vào đó đặt MPLBACKEND=Agg để tránh matplotlib dò tìm tkinter.
os.environ["MPLBACKEND"] = "Agg"

for mod_name in ("customtkinter", "tkinter_fix", "pygrabber",
                 "cv2_enumerate_cameras"):
    if mod_name not in sys.modules:
        sys.modules[mod_name] = types.ModuleType(mod_name)

# Stub modules.ui so modules.core can import it without Tkinter
# Stub modules.ui để modules.core import được mà không cần Tkinter
ui_stub = types.ModuleType("modules.ui")
ui_stub.update_status = lambda message: None
sys.modules["modules.ui"] = ui_stub

import cv2
import numpy as np
import gradio as gr

import modules.globals as globals

# Force headless mode so update_status() only prints, never touches UI
# Ép chế độ headless để update_status() chỉ in ra, không chạm vào giao diện
globals.headless = True

from modules.face_analyser import get_one_face, get_many_faces
from modules.processors.frame.face_swapper import (
    pre_check as swapper_pre_check,
    pre_start as swapper_pre_start,
    process_frame,
    process_image,
)
from modules.processors.frame.face_enhancer import (
    pre_check as enhancer_pre_check,
    process_frame as enhance_frame,
)
from modules.utilities import is_video


def init_pipeline():
    """Initialize the face swap pipeline with CUDA.

    Khởi tạo pipeline tráo khuôn mặt với CUDA.
    """
    globals.execution_providers = ["CUDAExecutionProvider", "CPUExecutionProvider"]
    globals.execution_threads = 4
    globals.keep_fps = True
    globals.keep_audio = True
    globals.video_encoder = "libx264"
    globals.video_quality = 18

    print("[deep-live-cam] Initializing face swapper... / Đang khởi tạo bộ tráo khuôn mặt...", flush=True)
    swapper_pre_check()
    print("[deep-live-cam] Initializing face enhancer... / Đang khởi tạo bộ tăng cường khuôn mặt...", flush=True)
    enhancer_pre_check()
    print("[deep-live-cam] Pipeline ready. / Pipeline đã sẵn sàng.", flush=True)


def swap_image(source_img, target_img, many_faces, enhance, mouth_mask):
    """Swap face(s) in a target image using the source face.

    Tráo (các) khuôn mặt trong ảnh mục tiêu bằng khuôn mặt nguồn.
    """
    if source_img is None or target_img is None:
        return None, ("Please upload both a source face and a target image. "
                      "/ Vui lòng tải lên cả khuôn mặt nguồn và ảnh mục tiêu.")

    globals.many_faces = many_faces
    globals.mouth_mask = mouth_mask
    globals.color_correction = True
    globals.face_swapper_enabled = True

    # Save inputs to temp files / Lưu dữ liệu vào tệp tạm
    tmp_dir = tempfile.mkdtemp()
    try:
        src_path = os.path.join(tmp_dir, "source.png")
        tgt_path = os.path.join(tmp_dir, "target.png")
        out_path = os.path.join(tmp_dir, "output.png")

        cv2.imwrite(src_path, cv2.cvtColor(source_img, cv2.COLOR_RGB2BGR))
        cv2.imwrite(tgt_path, cv2.cvtColor(target_img, cv2.COLOR_RGB2BGR))

        globals.source_path = src_path
        globals.target_path = tgt_path
        globals.output_path = out_path

        # Detect source face / Phát hiện khuôn mặt nguồn
        source_bgr = cv2.imread(src_path)
        source_face = get_one_face(source_bgr)
        if source_face is None:
            return None, ("No face detected in the source image. "
                          "/ Không phát hiện khuôn mặt trong ảnh nguồn.")

        # Process target / Xử lý ảnh mục tiêu
        target_bgr = cv2.imread(tgt_path)
        if many_faces:
            many = get_many_faces(target_bgr)
            if not many:
                return None, ("No faces detected in the target image. "
                              "/ Không phát hiện khuôn mặt nào trong ảnh mục tiêu.")
            # When globals.many_faces is True, one call swaps ALL faces in the frame.
            # Calling it repeatedly would re-swap already swapped faces.
            # Khi globals.many_faces=True, một lời gọi sẽ tráo TẤT CẢ khuôn mặt trong khung.
            # Gọi lặp lại sẽ tráo chồng lên các khuôn mặt đã tráo rồi.
            target_bgr = process_frame(source_face, target_bgr)
        else:
            target_face = get_one_face(target_bgr)
            if target_face is None:
                return None, ("No face detected in the target image. "
                              "/ Không phát hiện khuôn mặt trong ảnh mục tiêu.")
            target_bgr = process_frame(source_face, target_bgr)

        # Optionally enhance / Tăng cường chất lượng nếu chọn
        if enhance:
            target_bgr = enhance_frame(source_face, target_bgr)

        result_rgb = cv2.cvtColor(target_bgr, cv2.COLOR_BGR2RGB)
        return result_rgb, ("Face swap complete! / Đổi khuôn mặt hoàn tất!")
    except Exception as e:
        return None, f"Error: {e} / Lỗi: {e}"
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def swap_video(source_img, target_video, many_faces, enhance, mouth_mask, progress=gr.Progress()):
    """Swap face(s) in a target video using the source face.

    Tráo (các) khuôn mặt trong video mục tiêu bằng khuôn mặt nguồn.
    """
    if source_img is None or target_video is None:
        return None, ("Please upload both a source face and a target video. "
                      "/ Vui lòng tải lên cả khuôn mặt nguồn và video mục tiêu.")

    globals.many_faces = many_faces
    globals.mouth_mask = mouth_mask
    globals.color_correction = True
    globals.face_swapper_enabled = True

    tmp_dir = tempfile.mkdtemp()
    try:
        src_path = os.path.join(tmp_dir, "source.png")
        out_path = os.path.join(tmp_dir, "output.mp4")

        cv2.imwrite(src_path, cv2.cvtColor(source_img, cv2.COLOR_RGB2BGR))

        globals.source_path = src_path

        # Read source face / Đọc khuôn mặt nguồn
        source_bgr = cv2.imread(src_path)
        source_face = get_one_face(source_bgr)
        if source_face is None:
            return None, ("No face detected in the source image. "
                          "/ Không phát hiện khuôn mặt trong ảnh nguồn.")

        # Process video frame by frame / Xử lý video theo từng khung hình
        cap = cv2.VideoCapture(target_video)
        fps = cap.get(cv2.CAP_PROP_FPS) or 30
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        writer = cv2.VideoWriter(out_path, fourcc, fps, (width, height))

        frame_idx = 0
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Face swap / Tráo khuôn mặt
            result = process_frame(source_face, frame)

            # Enhance if requested / Tăng cường nếu được chọn
            if enhance:
                result = enhance_frame(source_face, result)

            writer.write(result)
            frame_idx += 1
            if total > 0:
                progress(frame_idx / total,
                         desc=f"Processing frame {frame_idx}/{total} "
                              f"/ Đang xử lý khung {frame_idx}/{total}")

        cap.release()
        writer.release()

        # Re-encode with ffmpeg for browser compatibility + copy audio
        # Mã hoá lại bằng ffmpeg để tương thích trình duyệt + sao chép âm thanh
        final_path = os.path.join(tmp_dir, "final.mp4")
        audio_flag = f'-i "{target_video}" -map 0:v -map 1:a? -c:a copy' if globals.keep_audio else ""
        cmd = f'ffmpeg -y -i "{out_path}" {audio_flag} -c:v libx264 -preset fast -crf {globals.video_quality} -movflags +faststart "{final_path}" 2>/dev/null'
        os.system(cmd)

        if os.path.exists(final_path):
            return final_path, (f"Video processed! {frame_idx} frames. "
                                f"/ Video đã xử lý! {frame_idx} khung hình.")
        return out_path, (f"Video processed! {frame_idx} frames. "
                          f"/ Video đã xử lý! {frame_idx} khung hình.")
    except Exception as e:
        return None, f"Error: {e} / Lỗi: {e}"


def swap_webcam(source_img, webcam_frame, many_faces, enhance, mouth_mask):
    """Process a single webcam frame for live face swap.

    Xử lý một khung webcam để tráo khuôn mặt trực tiếp.
    """
    if source_img is None or webcam_frame is None:
        return webcam_frame

    globals.many_faces = many_faces
    globals.mouth_mask = mouth_mask
    globals.color_correction = True
    globals.face_swapper_enabled = True

    # Get source face / Lấy khuôn mặt nguồn
    source_bgr = cv2.cvtColor(source_img, cv2.COLOR_RGB2BGR)
    source_face = get_one_face(source_bgr)
    if source_face is None:
        return webcam_frame

    # Process frame / Xử lý khung hình
    frame_bgr = cv2.cvtColor(webcam_frame, cv2.COLOR_RGB2BGR)
    result = process_frame(source_face, frame_bgr)
    if enhance:
        result = enhance_frame(source_face, result)

    return cv2.cvtColor(result, cv2.COLOR_BGR2RGB)


def build_ui():
    """Build the Gradio interface.

    Dựng giao diện Gradio.
    """
    with gr.Blocks(
        title="Deep-Live-Cam",
        theme=gr.themes.Soft(primary_hue="blue"),
    ) as demo:
        gr.Markdown(
            "# Deep-Live-Cam\n"
            "Real-time face swap powered by InsightFace + ONNX Runtime on DGX Spark\n"
            "/ Đổi khuôn mặt thời gian thực trên DGX Spark với InsightFace + ONNX Runtime"
        )

        with gr.Row():
            source_img = gr.Image(label="Source Face / Khuôn mặt nguồn", type="numpy")

        with gr.Row():
            many_faces = gr.Checkbox(label="Swap All Faces / Tráo tất cả khuôn mặt", value=False)
            enhance = gr.Checkbox(label="Face Enhancer (GFPGAN) / Tăng cường khuôn mặt (GFPGAN)", value=False)
            mouth_mask = gr.Checkbox(label="Mouth Mask / Che vùng miệng", value=False)

        with gr.Tabs():
            # --- Image Tab / Tab Ảnh ---
            with gr.TabItem("Image / Ảnh"):
                with gr.Row():
                    target_img = gr.Image(label="Target Image / Ảnh mục tiêu", type="numpy")
                    output_img = gr.Image(label="Result / Kết quả", type="numpy")
                img_status = gr.Textbox(label="Status / Trạng thái", interactive=False)
                img_btn = gr.Button("Swap Face / Đổi khuôn mặt", variant="primary")
                img_btn.click(
                    fn=swap_image,
                    inputs=[source_img, target_img, many_faces, enhance, mouth_mask],
                    outputs=[output_img, img_status],
                )

            # --- Video Tab / Tab Video ---
            with gr.TabItem("Video / Video"):
                target_video = gr.Video(label="Target Video / Video mục tiêu")
                output_video = gr.Video(label="Result / Kết quả")
                vid_status = gr.Textbox(label="Status / Trạng thái", interactive=False)
                vid_btn = gr.Button("Process Video / Xử lý video", variant="primary")
                vid_btn.click(
                    fn=swap_video,
                    inputs=[source_img, target_video, many_faces, enhance, mouth_mask],
                    outputs=[output_video, vid_status],
                )

            # --- Webcam Tab / Tab Webcam ---
            with gr.TabItem("Webcam / Webcam"):
                gr.Markdown(
                    "Upload a source face above, then start your webcam for live face swap.\n"
                    "/ Tải khuôn mặt nguồn ở trên, sau đó bật webcam để tráo khuôn mặt trực tiếp."
                )
                webcam_input = gr.Image(label="Webcam / Webcam", sources=["webcam"], streaming=True)
                webcam_output = gr.Image(label="Result / Kết quả", streaming=True)
                webcam_input.stream(
                    fn=swap_webcam,
                    inputs=[source_img, webcam_input, many_faces, enhance, mouth_mask],
                    outputs=webcam_output,
                    stream_every=0.1,
                )

    return demo


if __name__ == "__main__":
    init_pipeline()
    demo = build_ui()
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", "7860")),
        share=False,
    )
