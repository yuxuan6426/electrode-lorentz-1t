"""Pack MATLAB TrueColor PNG frames into 24-bit lossless animated WebP and compatible GIF."""
import sys
from pathlib import Path
from PIL import Image


def main():
    if len(sys.argv) < 5:
        raise SystemExit("Usage: pack_animation.py <frame_dir> <webp_out> <gif_out> <delay_ms> [end_delay_ms]")
    frame_dir = Path(sys.argv[1])
    webp_out = Path(sys.argv[2])
    gif_out = Path(sys.argv[3])
    delay_ms = int(sys.argv[4])
    end_delay_ms = int(sys.argv[5]) if len(sys.argv) > 5 else 650

    paths = sorted(frame_dir.glob("frame_*.png"))
    if not paths:
        raise RuntimeError(f"No frame_*.png files found in {frame_dir}")

    frames = []
    for p in paths:
        with Image.open(p) as im:
            frames.append(im.convert("RGB"))

    durations = [delay_ms] * len(frames)
    durations[0] = end_delay_ms
    durations[-1] = end_delay_ms

    # 1) 24-bit TrueColor lossless WebP animation (zero font quantization!)
    webp_tmp = webp_out.with_suffix(".tmp.webp")
    frames[0].save(
        webp_tmp,
        format="WEBP",
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=0,
        lossless=True,
        method=4,
    )
    webp_tmp.replace(webp_out)

    # 2) Compatible GIF (downscaled smoothly to 1440px wide, clean adaptive palette, pure white ground)
    gif_frames = []
    w0, h0 = frames[0].size
    target_w = min(w0, 1440)
    target_h = round(h0 * target_w / w0)
    for fr in frames:
        small = fr.resize((target_w, target_h), Image.Resampling.LANCZOS) if target_w < w0 else fr
        pal = small.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        gif_frames.append(pal)

    gif_tmp = gif_out.with_suffix(".tmp.gif")
    gif_frames[0].save(
        gif_tmp,
        format="GIF",
        save_all=True,
        append_images=gif_frames[1:],
        duration=durations,
        loop=0,
        optimize=True,
    )
    gif_tmp.replace(gif_out)


if __name__ == "__main__":
    main()
