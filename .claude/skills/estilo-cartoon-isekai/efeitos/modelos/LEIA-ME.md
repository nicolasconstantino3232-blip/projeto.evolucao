Redes de super-resolução Real-ESRGAN (autor: Xintao Wang e colaboradores, licença BSD-3-Clause), convertidas para ONNX:
- `traco_anime.onnx` = realesr-animevideov3 (linha limpa, estável entre quadros)
- `traco_geral.onnx` = realesr-general-x4v3 (detalhe do olho e da textura)
Baixadas do Hugging Face (skillsafe-ai/realesr-animevideov3 e Heliosoph/realesrgan-onnx). Usadas por `efeitos/quadro_2k.py`.

Rede de quadro intermediário RIFE 4.25 lite (autor: Zhewei Huang, "hzwer", licença MIT), convertida para ONNX por t9749 no Hugging Face (t9749/rife-4.25-lite-onnx):
- `quadro_do_meio.onnx`, usada por `efeitos/quadro_do_meio.py`
