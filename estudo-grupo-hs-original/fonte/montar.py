# Junta o modelo (estudo.html) com os dados (dados.json) e gera o arquivo final,
# pronto para abrir no navegador. Uso:  python montar.py
import json
from pathlib import Path

aqui = Path(__file__).resolve().parent
modelo = (aqui / "estudo.html").read_text(encoding="utf-8")
dados = (aqui / "dados.json").read_text(encoding="utf-8")
json.loads(dados)  # confere se o JSON está válido
if modelo.count("__DADOS__") != 1:
    raise SystemExit("O modelo precisa ter exatamente um marcador __DADOS__.")
saida = aqui.parent / "Estudo de Grupo HS.html"
saida.write_text(modelo.replace("__DADOS__", dados.replace("<", "\\u003c")), encoding="utf-8")
print("Gerado:", saida)
