# 📦 Dashboard Logístico - Análise de Performance de Entregas

## 📊 Sobre o projeto

Este projeto tem como objetivo simular um **cenário real de análise de dados logísticos**, utilizando uma base de dados sintética para construção de indicadores operacionais e visualização interativa.

O dashboard foi desenvolvido com **Python** e **Streamlit**, permitindo acompanhar métricas importantes para a operação logística, como desempenho de entregas, custos e eficiência de transportadoras.

O projeto simula um ambiente comum em áreas de:
- Analytics
- BI
- Operações logísticas
- Projetos de dados

---

## 🎯 Objetivos

- Demonstrar aplicação prática de análise de dados em logística  
- Criar indicadores operacionais (KPIs)  
- Construir um dashboard interativo  
- Simular um pipeline simples de dados para portfólio profissional  

---

## 📦 Indicadores (KPIs)

O dashboard apresenta os seguintes indicadores:

- Total de entregas
- OTIF (% entregas no prazo)
- Lead Time médio
- Frete médio
- Distância média
- Volume por região
- Atrasos por transportadora
- Evolução mensal de pedidos

---

## 🗂 Estrutura do projeto


projeto_streamlit/
│
├─ data/
│ └─ entregas_fake.csv
│
├─ app.py
├─ generate_data.py
├─ requirements.txt
└─ README.md


---

## 🛠 Tecnologias utilizadas

- Python  
- Pandas  
- NumPy  
- Streamlit  
- Plotly  

---

## ▶️ Como executar o projeto

### 1. Clonar o repositório

bash

git clone https://github.com/seu-repositorio/logistics-dashboard.git
cd logistics-dashboard

2. Criar ambiente virtual

        python -m venv venv

Ativar:

Windows

        venv\Scripts\activate

Mac/Linux

        source venv/bin/activate


3. Instalar as dependências
        pip install -r requirements.txt
4. Executar o dashboard
        streamlit run app.py

O projeto abrirá automaticamente no navegador:

http://localhost:8501


🧪 Base de dados

Os dados utilizados são sintéticos, gerados via Python, simulando:

pedidos
transportadoras
prazos de entrega
custos logísticos
regiões de entrega
Isso permite reproduzir cenários reais sem utilizar dados sensíveis.

📈 Possíveis evoluções do projeto

Inclusão de filtros interativos
Modelagem dimensional (Star Schema)
Pipeline de dados (camadas bronze/silver/gold)
Deploy em nuvem
Previsão de atraso com Machine Learning


👨‍💻 Autor

Projeto desenvolvido por **Adriano Soares**, unindo experiência em logística e análise de dados.