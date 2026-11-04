# Gestor Financeiro Pessoal (FinancesApp)

Uma aplicação web moderna, responsiva e leve para controle de finanças pessoais, desenvolvida inteiramente com **HTML5**, **Tailwind CSS** e **JavaScript Vanilla**, utilizando o armazenamento local (`localStorage`) do navegador para persistência segura dos dados.

---

## 🚀 Funcionalidades

*   **Dashboard Interativo:** Indicadores em tempo real (KPIs) mostrando o Saldo Atual, o Total de Receitas e o Total de Despesas.
*   **Gestão Completa de Transações:** Adicione, filtre e remova receitas ou despesas com categorias personalizadas.
*   **Cálculo Preciso:** Conversão automática de valores para centavos nos bastidores, eliminando erros comuns de arredondamento de ponto flutuante em JavaScript.
*   **Filtros e Busque Rápida:** Busque transações por descrição ou categoria e filtre rapidamente por tipo (Receitas vs Despesas).
*   **Notificações Toast Modernas:** Alertas visuais elegantes para confirmação de ações, substituindo os alertas nativos do navegador.
*   **Design Responsivo:** Interface limpa construída com Tailwind CSS, adaptada perfeitamente para computadores, tablets e smartphones.

---

## 🛠️ Tecnologias Utilizadas

*   **HTML5:** Estrutura semântica da aplicação.
*   **Tailwind CSS (via CDN):** Framework utilitário para estilização rápida e moderna.
*   **JavaScript (ES6+):** Lógica de negócios, manipulação do DOM e gerenciamento de estado local.
*   **FontAwesome & Google Fonts:** Ícones e tipografia padrão (`Inter`).
*   **LocalStorage:** Banco de dados nativo do navegador para salvamento dos lançamentos.

---

## 📦 Como Executar o Projeto

Como a aplicação é construída em um **único arquivo HTML estruturado** (contendo estilização e lógica integradas), executá-la é extremamente simples:

1. Salve o código fornecido em um arquivo chamado `index.html`.
2. Dê um clique duplo no arquivo para abri-lo em **qualquer navegador web moderno** (Google Chrome, Mozilla Firefox, Microsoft Edge, Safari).
3. Pronto! O aplicativo estará rodando localmente sem a necessidade de instalar servidores, Node.js ou dependências complexas.

---

## 📂 Estrutura do Arquivo Único

O projeto segue o padrão de arquivo único para máxima portabilidade:
*   `<!DOCTYPE html>`: Cabeçalho com importação do Tailwind CSS e FontAwesome.
*   `<aside>` / `<main>`: Estrutura da barra lateral de navegação e painéis dinâmicos (Dashboard e Histórico).
*   `<div id="transaction-modal">`: Modal flutuante interativo para cadastro de novas movimentações.
*   `<script>`: Contém todo o motor de estado em JavaScript, funções de persistência no `localStorage`, formatadores monetários e tratamentos de interface.

---

## 🔒 Privacidade e Segurança de Dados

Como os dados são salvos exclusivamente no `localStorage` do seu navegador:
*   Suas informações financeiras **nunca são enviadas** para servidores externos.
*   Caso limpe os dados de navegação ou o cachê do navegador, os lançamentos cadastrados serão apagados (recomenda-se exportar ou expandir para um backend com banco de dados em evoluções futuras).

---

## 💡 Próximos Passos Sugeridos para Evolução

Se desejar expandir este projeto para um ambiente de produção completo, você pode:
1. Integrar um backend em **Node.js com Express** e um banco de dados relacional (**PostgreSQL**).
2. Adicionar gráficos visuais interativos utilizando bibliotecas como **Chart.js** para análise de despesas por categoria.
3. Implementar autenticação de usuários com **JWT**.