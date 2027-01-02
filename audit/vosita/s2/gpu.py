# Nutqni tanish modeli: GPU=1 bo'lsa videokartada (kompyuterda bor CUDA kutubxonalari bilan, hech narsa yuklab olinmaydi), aks holda protsessorda
ILDIZ=__import__('os').environ.get('F10_ILDIZ') or __import__('os').path.abspath(__file__+'/../../../..').replace('\\','/')   # loyiha papkasi
VOSITA=__import__('os').path.abspath(__file__+'/../..').replace('\\','/')
import glob,os
os.environ['HF_HUB_OFFLINE']='1'
def model(ip=4):
    if os.environ.get('GPU'):
        d=[p.replace('/','\\') for p in glob.glob(os.environ.get('CUDA_KUTUBXONA',os.environ.get('LOCALAPPDATA','')+'/Programs/Ollama/lib/ollama')+'/*') if glob.glob(p+'/cublas64_12.dll')]; os.environ['PATH']=d[0]+';'+os.environ['PATH']; os.add_dll_directory(d[0])
    from faster_whisper import WhisperModel
    mp=os.environ.get('WHISPER_TINY') or os.environ['WHISPER_TINY']
    return WhisperModel(mp,device='cuda',compute_type='int8_float16',cpu_threads=ip) if os.environ.get('GPU') else WhisperModel(mp,device='cpu',compute_type='int8',cpu_threads=ip)
