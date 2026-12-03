#!/usr/bin/env python3
"""Three short Reels from the Higgsfield bathroom-build clips (owner, 2 Dec 2026: "viral content").
Usage: python3 make_reels.py   (needs ffmpeg; writes out/*.mp4 and out/*-cover.jpg)
Look: photo first, one small serif line, no boxes. Words sit between 300px and 1500px so Instagram's buttons don't cover them."""
import os, subprocess
D = os.path.dirname(os.path.abspath(__file__))
MUSIC = os.path.join(D, "..", "finish-it-right", "v2", "source", "music")
IT, RG = f"{D}/instrument-serif-latin-400-italic.woff", f"{D}/instrument-serif-latin-400-normal.woff"
def txt(s, y, size, t0, t1, font=IT, fade=.4, ink=False):   # ink=True: navy words for light pictures
    a = f"if(lt(t,{t0}),0,if(lt(t,{t0+fade}),(t-{t0})/{fade},if(lt(t,{t1-fade}),1,if(lt(t,{t1}),({t1}-t)/{fade},0))))"
    return (f"drawtext=fontfile={font}:text='{s}':fontcolor={'0x15213a' if ink else 'white'}:fontsize={size}:x=(w-text_w)/2:y={y}:alpha='{a}':"
            f"shadowcolor={'white@0.5' if ink else 'black@0.5'}:shadowx=0:shadowy=2")
def run(name, inputs, flt, total, music):
    flt += f";[{len(inputs)}:a]atrim=0:{total},afade=t=in:d=0.6,afade=t=out:st={total-1.5}:d=1.5,loudnorm=I=-18[a]"
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for i in inputs: cmd += i
    cmd += ["-i", f"{MUSIC}/{music}", "-filter_complex", flt, "-map", "[v]", "-map", "[a]", "-t", str(total), "-r", "30",
            "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", f"{D}/out/{name}.mp4"]
    subprocess.run(cmd, check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(total - 1.2), "-i", f"{D}/out/{name}.mp4", "-frames:v", "1", "-q:v", "3", f"{D}/out/{name}-cover.jpg"], check=True)
    print(name, total)
os.makedirs(f"{D}/out", exist_ok=True)
# 1. Charcoal bathroom builds itself: 8 s clip, last frame held 2 s.
run("01-charcoal-build", [["-i", f"{D}/src-charcoal-build-tall.mp4"]],
    "[0:v]tpad=stop_mode=clone:stop_duration=2,fps=30,scale=1080:1920,setsar=1," + txt("Watch this bathroom", 300, 88, .3, 3.6) + "," + txt("come together.", 400, 88, .3, 3.6) + "," +
    txt("Every piece is in our range.", 310, 78, 7.6, 10) + "," + txt("Excellent Tiling Services · Maddington", 420, 42, 7.9, 10, RG) + "[v]", 10, "spacey-lofi.mp3")
# 2. Golden bathroom, bare walls to finished: 14 s clip played at 1.5x, last frame held 2 s.
run("02-golden-build", [["-i", f"{D}/src-golden-build-tall.mp4"]],
    "[0:v]setpts=PTS/1.5,tpad=stop_mode=clone:stop_duration=2,fps=30,scale=1080:1920,setsar=1," + txt("Bare walls.", 300, 96, .3, 2.6, ink=True) + "," +
    txt("Tiles first.", 300, 96, 3.0, 5.2, ink=True) + "," + txt("Then everything else.", 300, 88, 5.6, 8.4, ink=True) + "," +
    txt("Tiles, vanity, tapware, mirror, screen.", 300, 60, 9.0, 11.3, ink=True) + "," + txt("One showroom in Maddington.", 385, 46, 9.3, 11.3, RG, ink=True) + "[v]", 11.3, "uplifting-ambient.mp3")
# 3. "1 or 2?": the two finished rooms, a question that asks for a comment.
z = "zoompan=z='1+0.05*on/105':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,setsar=1"
run("03-one-or-two", [["-loop", "1", "-t", "4", "-i", f"{D}/src-golden-finished.jpg"], ["-loop", "1", "-t", "4", "-i", f"{D}/src-charcoal-finished.jpg"]],
    f"[0:v]scale=2160:3840,{z},{txt('1', 270, 190, .2, 3.4, RG, ink=True)},{txt('Warm and golden', 480, 72, .4, 3.4, ink=True)}[a0];"
    f"[1:v]scale=2160:3840,{z},{txt('2', 270, 190, .2, 2.8, RG)},{txt('Dark and moody', 480, 72, .4, 2.8)}[a1];"
    f"[a0][a1]xfade=transition=fade:duration=0.5:offset=3.0,tpad=stop_mode=clone:stop_duration=2.5,{txt('Which bathroom is yours?', 300, 84, 6.2, 9)},{txt('Comment 1 or 2.', 410, 54, 6.5, 9, RG)}[v]", 9, "lofi-guitar.mp3")
