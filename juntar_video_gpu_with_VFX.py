import subprocess

video_name1, video_name2, extensao = "REC-0002-A", "REC-0003-A", ".mp4"
output_name = f"{video_name1}_{video_name2}{extensao}"

# Comando FFmpeg para decodificar na GPU, concatenar e codificar na GPU (NVIDIA)
command = [
    'ffmpeg',
    '-hwaccel', 'cuda',               # Decodifica o vídeo de entrada na GPU
    '-hwaccel_output_format', 'cuda', # Mantém os frames na memória da GPU
    '-i', f"{video_name1}{extensao}",
    '-i', f"{video_name2}{extensao}",
    
    # Filtro de concatenação (ajuste 'a=1' se os vídeos tiverem áudio)
    '-filter_complex', "[0:v][1:v]concat=n=2:v=1:a=0[v]", 
    '-map', '[v]',
    
    # Codificação na GPU
    '-c:v', 'h264_nvenc',
    '-preset', 'p4',
    '-cq', '19',
    
    output_name,
    '-y' # Sobrescrever arquivo se existir
]

# Executa o comando
subprocess.run(command, check=True)