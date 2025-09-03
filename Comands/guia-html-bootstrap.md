# 📚 Guia Educacional: Explicação Detalhada do HTML + Bootstrap

## 🎯 Objetivo
Este guia explica linha por linha o arquivo `home.html` para que você compreenda cada conceito e não fique dependente de IA para programar HTML/CSS.

---

## 📄 Estrutura do Documento

### **Linha 1: Django Template Tag**
```html
{% load django_bootstrap5 %}
```
- **O que faz:** Carrega as funções do Django Bootstrap5 no template
- **Por que usar:** Permite usar tags como `{% bootstrap_css %}` e `{% bootstrap_javascript %}`

### **Linha 2: DOCTYPE**
```html
<!DOCTYPE html>
```
- **O que faz:** Declara que este é um documento HTML5
- **Por que importante:** Garante que o navegador interprete o código como HTML5 moderno

### **Linha 3: Tag HTML**
```html
<html lang="pt-br">
```
- **`lang="pt-br"`:** Define o idioma como português brasileiro
- **Por que usar:** Ajuda leitores de tela e SEO do Google

---

## 🔧 Seção HEAD

### **Linha 5: Meta Charset**
```html
<meta charset="UTF-8">
```
- **O que faz:** Define a codificação de caracteres
- **UTF-8:** Suporta acentos, emojis e caracteres especiais
- **Sem isso:** Acentos apareceriam como símbolos estranhos

### **Linha 6: Meta Viewport (MUITO IMPORTANTE)**
```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```
**Explicação detalhada:**
- **`name="viewport"`:** Controla como a página é exibida em dispositivos móveis
- **`width=device-width`:** Largura da página = largura da tela do dispositivo
- **`initial-scale=1`:** Zoom inicial de 100% (sem zoom)

**Por que é crucial:**
- **Sem essa linha:** Página aparece "miniaturizada" no celular
- **Com essa linha:** Página se adapta perfeitamente ao tamanho da tela

### **Linha 8: Bootstrap CSS**
```html
{% bootstrap_css %}
```
- **O que faz:** Inclui automaticamente o CSS do Bootstrap
- **Equivale a:** `<link rel="stylesheet" href="bootstrap.css">`

---

## 🎨 Sistema de Grid do Bootstrap

### **Container (Linha 12)**
```html
<div class="container mt-5">
```
**Classes explicadas:**
- **`container`:** 
  - Cria uma área centralizada com largura máxima
  - Adiciona margens automáticas (centraliza o conteúdo)
  - **Larguras:** 1140px (desktop), 960px (tablet), 540px (mobile)
- **`mt-5`:**
  - **mt** = margin-top (margem superior)
  - **5** = 3rem (48px) de espaço
  - **Escala:** 0, 1, 2, 3, 4, 5 (0px, 4px, 8px, 16px, 24px, 48px)

### **Row (Linha 13)**
```html
<div class="row">
```
- **O que faz:** Cria uma linha horizontal no sistema de grid
- **Função:** Prepara para receber colunas (`col-*`)
- **Técnico:** Usa flexbox para organizar as colunas

### **Coluna (Linha 14)**
```html
<div class="col-12">
```
- **`col-12`:** Ocupa 12 colunas de 12 possíveis = 100% da largura
- **Sistema de 12 colunas:** Bootstrap divide a tela em 12 partes
- **Exemplos:**
  - `col-6` = 50% da largura (6/12)
  - `col-4` = 33.33% da largura (4/12)
  - `col-3` = 25% da largura (3/12)

---

## 🃏 Componentes Card

### **Card Container (Linha 15)**
```html
<div class="card">
```
- **O que é:** Componente Bootstrap para criar "cartões"
- **Visual:** Caixa com bordas arredondadas e sombra sutil
- **Uso:** Organizar conteúdo de forma elegante

### **Card Header (Linha 16)**
```html
<div class="card-header d-flex justify-content-between align-items-center">
```
**Classes Flexbox explicadas:**
- **`card-header`:** Cabeçalho do card com background diferenciado
- **`d-flex`:** Ativa o flexbox (display: flex)
- **`justify-content-between`:** Distribui itens nas extremidades (espaço entre)
- **`align-items-center`:** Alinha itens verticalmente no centro

### **Título (Linha 17)**
```html
<h2 class="mb-0">Bem-vindo {{ nome }}!</h2>
```
- **`mb-0`:** margin-bottom = 0 (remove espaço inferior)
- **`{{ nome }}`:** Variável Django que será substituída pelo nome real

### **Botão (Linha 18-20)**
```html
<a href="{% url 'tarefas:adicionar' %}" class="btn btn-success">
    <i class="bi bi-plus-circle"></i> Nova Tarefa
</a>
```
**Classes do botão:**
- **`btn`:** Classe base para todos os botões Bootstrap
- **`btn-success`:** Cor verde (sucesso)
- **`bi bi-plus-circle`:** Ícone do Bootstrap Icons

---

## 📊 Tabelas Bootstrap

### **Table Responsive (Linha 25)**
```html
<div class="table-responsive">
```
- **O que faz:** Permite scroll horizontal em telas pequenas
- **Sem isso:** Tabela "quebraria" no mobile

### **Table Classes (Linha 26)**
```html
<table class="table table-striped table-hover">
```
**Classes da tabela:**
- **`table`:** Estilo básico Bootstrap para tabelas
- **`table-striped`:** Linhas alternadas (zebra)
- **`table-hover`:** Destaque ao passar o mouse

### **Table Head (Linha 27)**
```html
<thead class="table-dark">
```
- **`table-dark`:** Cabeçalho com fundo escuro e texto branco

---

## 🏷️ Badges e Estados

### **Badges (Linhas 41-45)**
```html
{% if tarefa.completo %}
    <span class="badge bg-success">Completo</span>
{% else %}
    <span class="badge bg-warning">Incompleto</span>
{% endif %}
```
**Classes dos badges:**
- **`badge`:** Cria um "selo" pequeno e arredondado
- **`bg-success`:** Fundo verde (para completo)
- **`bg-warning`:** Fundo amarelo (para incompleto)

---

## 🔘 Grupos de Botões

### **Button Group (Linha 49)**
```html
<div class="btn-group" role="group">
```
- **`btn-group`:** Agrupa botões lado a lado
- **`role="group"`:** Acessibilidade para leitores de tela

### **Botões Pequenos (Linhas 50-52)**
```html
<a href="{% url 'tarefas:editar' tarefa.id %}" class="btn btn-sm btn-outline-primary">
```
**Classes explicadas:**
- **`btn-sm`:** Botão pequeno (small)
- **`btn-outline-primary`:** Botão com borda azul e fundo transparente

---
-