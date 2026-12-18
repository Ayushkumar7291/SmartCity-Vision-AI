import streamlit as st
from pathlib import Path
from src.video.processor import VideoProcessor

st.set_page_config(
    page_title="SmartCity Vision AI",
    page_icon="🚦",
    layout="wide"
)

st.title("🚦 SmartCity Vision AI")
st.subheader("Intelligent Traffic Monitoring System")

st.markdown(
    "Upload a traffic video to detect and analyze vehicles using YOLO11."
)

uploaded_file = st.file_uploader(
    "Upload Traffic Video",
    type=["mp4", "avi", "mov", "mkv"]
)

if uploaded_file is not None:
    st.video(uploaded_file)

    if st.button("Start Traffic Analysis", type="primary"):
        input_path = Path("outputs/uploaded_video.mp4")
        output_path = Path("outputs/processed_video.mp4")

        input_path.parent.mkdir(parents=True, exist_ok=True)
        input_path.write_bytes(uploaded_file.getvalue())

        try:
            with st.spinner("Loading YOLO11 and processing video..."):
                processor = VideoProcessor()
                processor.process(input_path, output_path)

            st.success("Video processing completed!")

            if output_path.exists():
                st.subheader("Processed Video")
                st.video(str(output_path))

        except Exception as error:
            st.error(f"Processing failed: {error}")

st.divider()
st.caption("SmartCity Vision AI | Built with Python, YOLO11 and OpenCV")
