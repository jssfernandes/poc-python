# para moviepy 1x
# from moviepy.editor import vfx, VideoFileClip, concatenate_videoclips # vfx é utilizado para aplicar efeitos no video
# video_name1, video_name2, extensao = "REC-0014-A", "REC-0015-A", ".mp4"
# video1 = VideoFileClip(video_name1 + extensao)
# video2 = VideoFileClip(video_name2 + extensao)

# video_concatenado = concatenate_videoclips([video1, video2])

# video_concatenado.write_videofile(f"{video_name1}_{video_name2}")


# para moviepy 12x
from moviepy import VideoFileClip, concatenate_videoclips # vfx é utilizado para aplicar efeitos no video
video_name1, video_name2, extensao = "REC-0001-A", "REC-0002-A", ".mp4"
video1 = VideoFileClip(video_name1 + extensao)
video2 = VideoFileClip(video_name2 + extensao)

video_concatenado = concatenate_videoclips([video1, video2])

video_concatenado.write_videofile(f"{video_name1}_{video_name2}{extensao}")
