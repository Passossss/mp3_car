"""
Script para baixar músicas do YouTube em MP3
Usa yt-dlp para buscar e baixar as músicas automaticamente
"""

import os
import sys
import time

def instalar_dependencias():
    """Instala yt-dlp se não estiver instalado e atualiza para versão mais recente"""
    try:
        import yt_dlp
        print("✅ yt-dlp já está instalado")
        print("🔄 Atualizando yt-dlp para versão mais recente...")
        os.system(f"{sys.executable} -m pip install --upgrade yt-dlp")
        print("✅ yt-dlp atualizado!")
    except ImportError:
        print("📦 Instalando yt-dlp...")
        os.system(f"{sys.executable} -m pip install -U yt-dlp")
        print("✅ yt-dlp instalado com sucesso!")

def baixar_musica(nome_musica, pasta_destino="musicas_mp3"):
    """
    Baixa uma música do YouTube e converte para MP3
    
    Args:
        nome_musica: Nome da música para buscar
        pasta_destino: Pasta onde salvar os arquivos
    """
    import yt_dlp
    
    # Criar pasta se não existir
    if not os.path.exists(pasta_destino):
        os.makedirs(pasta_destino)
    
    # Configurações para o yt-dlp com correções para erro 403
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': os.path.join(pasta_destino, '%(title)s.%(ext)s'),
        'quiet': False,
        'no_warnings': False,
        'default_search': 'ytsearch1',
        'noplaylist': True,
        # Correções para erro 403
        'extractor_args': {
            'youtube': {
                'player_client': ['android', 'web'],
                'skip': ['hls', 'dash']
            }
        },
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-us,en;q=0.5',
            'Sec-Fetch-Mode': 'navigate',
        },
        'extractor_retries': 3,
        'fragment_retries': 3,
        'retry_sleep_functions': {
            'http': lambda n: 3 * n,
            'fragment': lambda n: 2 * n,
            'extractor': lambda n: 5 * n,
        },
    }
    
    try:
        print(f"\n🎵 Buscando: {nome_musica}")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([f"ytsearch1:{nome_musica}"])
        print(f"✅ Download concluído: {nome_musica}")
        time.sleep(2)  # Delay de 2 segundos entre downloads
        return True
    except Exception as e:
        print(f"❌ Erro ao baixar {nome_musica}: {str(e)}")
        time.sleep(3)  # Delay maior em caso de erro
        return False

def main():
    """Função principal"""
    print("=" * 60)
    print("🎧 DOWNLOADER DE MÚSICAS DO YOUTUBE - MP3")
    print("=" * 60)
    
    # Instalar dependências
    instalar_dependencias()
    
    # Lista de músicas para baixar
    musicas = [
        "Toma Gostosona",
        "BACKSTAGE",
        "Aí Já Era / Madrid / Cigana - Ao Vivo",
        "Gauchinha",
        "92 Explorer",
        "HIGHEST IN THE ROOM",
        "I'm the One feat Justin Bieber Quavo Chance the Rapper",
        "Look Alive feat Drake",
        "Largado Às Traças - Ao Vivo",
        "Pela Última Vez - Ao Vivo",
        "Apelido Carinhoso",
        "Caos De Alguém - Ao Vivo",
        "Apaga Apaga Apaga - Ao Vivo",
        "Outro Personagem - Ao Vivo",
        "Tubarões - Ao Vivo",
        "Selvagem",
        "The Cypher Defect 2",
        "AFTER DO CHEFE feat Galdino",
        "Músicas de amor nunca mais",
        "No Pole",
        "Woman",
        "SENTE MAIS - SUPER SLOWED",
        "TORE UP",
        "Enemies feat DaBaby",
        "Pra Você - Live",
        "Um Dia Te Levo Comigo / Do Brasil à Argentina - Ao Vivo",
        "Tem Nada A Ver / Te Cuida, Coração - Ao Vivo Em Goiânia",
        "Esqueci Você - Ao Vivo",
        "Tempo Ao Tempo / Amor Não Vai Faltar - Ao Vivo",
        "A Gente Bota Pra Quebrar - Ao Vivo Na Ilha Da Magia",
        "tudo que a fé pode tocar",
        "Bebe e Vem Me Procurar / Quem Ama Sente Saudade - Ao Vivo",
        "Poesia Acústica #12 Pra Sempre",
        "TE FALAR BEM A VERDADE",
        "Entao Pode Ir / Hoje Sonnei Com você / Entao Valeu - Ao Vivo",
        "Unforgettable",
        "Olha pra Minha Cara Não",
        "04AM",
        "Ilusão De Ótica - Ao Vivo",
        "goosebumps",
        "Sucker for Pain with Wiz Khalifa Imagine Dragons Logic",
        "Mask Off",
        "That's What I Like",
        "One Dance",
        "Sorry",
        "Swimming Pools (Drank)",
        "Dark Horse",
        "Estratégia",
        "manchild sabrina c",
        "ZORRO DO ASFALTO HGUNGRIA",
        "DTMF BAD BUNNY",
        "Chatão",
        "5g de Gelo FunkHall",
        "Carnívoro",
        "SET DJ YURI PEDRADA - TRAVA CHIP",
        "Aquele Lugar - Ao Vivo",
        "O Álvo feat Henrique Juliano - Ao Vivo",
        "Cara da Serenata - Live",
        "Mistura Louca - Ao Vivo",
        "Um Lugarzinho Na Sua Cama",
        "Bobeia pra Ver",
        "Jogado Na Rua",
        "Minha namorada - Ao Vivo",
        "Vitamina C - Ao Vivo",
        "Vai Me Dando Corda - Ao Vivo",
    ]
    
    print(f"\n📋 Total de músicas: {len(musicas)}")
    print(f"💾 Pasta de destino: musicas_mp3/")
    print("\n" + "=" * 60)
    
    # Contador de sucesso
    sucesso = 0
    falhas = 0
    
    # Baixar cada música
    for i, musica in enumerate(musicas, 1):
        print(f"\n[{i}/{len(musicas)}]", end=" ")
        if baixar_musica(musica):
            sucesso += 1
        else:
            falhas += 1
    
    # Relatório final
    print("\n" + "=" * 60)
    print("🎉 DOWNLOAD CONCLUÍDO!")
    print(f"✅ Sucesso: {sucesso}")
    print(f"❌ Falhas: {falhas}")
    print(f"📁 Músicas salvas em: {os.path.abspath('musicas_mp3')}")
    print("=" * 60)

if __name__ == "__main__":
    main()
