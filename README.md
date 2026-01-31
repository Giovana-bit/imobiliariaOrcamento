# 🏠 Imobiliária R.M – Gerador de Orçamento de Aluguel

Este projeto consiste em uma aplicação web desenvolvida em **Python com Flask**, cujo objetivo é automatizar a geração de orçamentos de aluguel de imóveis, conforme regras definidas pela empresa **R.M Imobiliária**.

A aplicação permite ao usuário selecionar o tipo de imóvel, quantidade de quartos, vagas de garagem, existência de crianças e número de parcelas do contrato, realizando automaticamente os cálculos e gerando um arquivo CSV com as parcelas mensais.

---

## 🎯 Objetivo do Projeto

Automatizar o processo de cálculo do aluguel mensal e do contrato imobiliário, facilitando a geração de orçamentos claros e organizados para clientes da imobiliária.

---

## 🛠️ Tecnologias Utilizadas

- Python 3  
- Flask  
- HTML5  
- CSS3  
- CSV (manipulação de arquivos)

---

## 📁 Estrutura do Projeto

projeto/
├── app.py  
├── parcelas.csv  
├── templates/  
│   └── index.html  
└── static/  
    └── style.css  

---

## ⚙️ Funcionalidades

- Seleção do tipo de imóvel (Apartamento, Casa ou Estúdio)
- Cálculo automático do valor base
- Acréscimos conforme quartos e vagas de garagem
- Desconto de 5% para apartamentos sem crianças
- Cálculo do valor mensal do aluguel
- Parcelamento do contrato em até 5 vezes
- Geração automática de arquivo CSV com 12 meses
- Exibição do resultado na tela

---

## 📐 Regras de Negócio

- Apartamento: R$ 700,00 (1 quarto)
- Casa: R$ 900,00 (1 quarto)
- Estúdio: R$ 1.200,00

Acréscimos:
- Apartamento 2 quartos: + R$ 200,00
- Casa 2 quartos: + R$ 250,00
- Garagem (Casa/Apartamento): + R$ 300,00 por vaga
- Estúdio: 
  - 2 vagas: + R$ 250,00
  - Vagas extras: + R$ 60,00 cada

Desconto:
- 5% para apartamentos sem crianças

---

## ▶️ Como Executar

1. Instale o Flask:
pip install flask

2. Execute o projeto:
python app.py

3. Acesse no navegador:
http://127.0.0.1:5000

---

## 👩‍💻 Autora

Giovana dos Santos  
Projeto acadêmico – Algorithmic Thinking & Introduction to Object-Oriented Programming