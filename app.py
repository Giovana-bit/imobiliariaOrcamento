# Estrutura do Projeto
# 
# projeto/
# ├── app.py
# ├── templates/
# │   └── index.html
# └── static/
#     └── style.css

from flask import Flask, render_template, request
import csv

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    resultado = False
    mensal = 0
    parcelas = 1
    valor_parcela = 0

    if request.method == "POST":

        tipo = request.form["tipo"]
        quartos = int(request.form["quartos"])
        garagem = int(request.form["garagem"])
        crianca = request.form["crianca"]
        parcelas = int(request.form["parcelas"])

        # Valor base
        if tipo == "apartamento":
            valor = 700
        elif tipo == "casa":
            valor = 900
        else:
            valor = 1200

        # Quartos
        if tipo == "apartamento" and quartos == 2:
            valor += 200

        if tipo == "casa" and quartos == 2:
            valor += 250

        # Garagem
        if tipo in ["apartamento", "casa"]:
            valor += garagem * 300

        if tipo == "estudio":
            if garagem >= 2:
                valor += 250
                if garagem > 2:
                    valor += (garagem - 2) * 60

        # Desconto
        if tipo == "apartamento" and crianca == "nao":
            valor -= valor * 0.05

        mensal = round(valor, 2)

        # Contrato
        contrato = 2000
        valor_parcela = round(contrato / parcelas, 2)

        # Gerar CSV organizado
        with open("parcelas.csv", "w", newline="", encoding="utf-8-sig") as arq:
            writer = csv.writer(arq, delimiter=";")

            # Cabeçalho
            writer.writerow([
                "Mês",
                "Aluguel Mensal (R$)",
                "Parcela do Contrato (R$)",
                "Total do Mês (R$)"
            ])

            parcela_contrato = round(contrato / parcelas, 2)

            # 12 meses (DENTRO do with)
            for i in range(1, 13):
                total_mes = round(mensal + parcela_contrato, 2)

                writer.writerow([
                    i,
                    mensal,
                    parcela_contrato,
                    total_mes
                ])

        resultado = True

    return render_template(
        "index.html",
        resultado=resultado,
        mensal=mensal,
        parcelas=parcelas,
        valor_parcela=valor_parcela
    )


if __name__ == "__main__":
    app.run(debug=True)