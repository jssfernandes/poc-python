from moviepy import VideoFileClip, concatenate_videoclips

video_name1, video_name2, extensao = "REC-0002-A", "REC-0003-A", ".mp4"
video1 = VideoFileClip(video_name1 + extensao)
video2 = VideoFileClip(video_name2 + extensao)

video_concatenado = concatenate_videoclips([video1, video2])
output_name = f"{video_name1}_{video_name2}{extensao}"

# Escolha o encoder da sua GPU:
# NVIDIA: 'h264_nvenc' (ou 'hevc_nvenc' para H.265)
# AMD: 'h264_amf'
# Intel: 'h264_qsv'
gpu_encoder = 'h264_nvenc' 

video_concatenado.write_videofile(
    output_name,
    codec=gpu_encoder,
    # Parâmetros extras para o FFmpeg otimizar o uso da GPU
    ffmpeg_params=[
        '-preset', 'p4',      # Velocidade/Qualidade (p1 é mais rápido, p7 é mais lento/melhor)
        '-b:v', '5M',         # Bitrate alvo
        '-rc', 'vbr',         # Variable Bitrate
        '-cq', '19',          # Constant Quality (quanto menor, melhor a qualidade, similar ao CRF)
    ],
    logger=None # Remove a barra de progresso se quiser limpar o console
)
