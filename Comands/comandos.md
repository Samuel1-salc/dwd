# Comandos para criação de ambiente de desenvolvimento python em linux

### 1° - python3 -m venv venv 
*** - para criação do ambiente**

### 2° - source venv/bin/activate 
*** - para ativação do ambiente**

---

# Comandos Django - manage.py

## 🚀 **Comandos Básicos**

### **Iniciar o servidor de desenvolvimento**
```bash
python manage.py runserver
python manage.py runserver 8080  # porta específica
python manage.py runserver 0.0.0.0:8000  # acessível na rede
```

### **Criar superusuário (admin)**
```bash
python manage.py createsuperuser
```

### **Verificar problemas no projeto**
```bash
python manage.py check
```

---

## 📊 **Banco de Dados**

### **Criar migrações**
```bash
python manage.py makemigrations
python manage.py makemigrations app_name  # app específico
```

### **Aplicar migrações**
```bash
python manage.py migrate
python manage.py migrate app_name  # app específico
python manage.py migrate --fake  # fingir que foi aplicada
```

### **Verificar status das migrações**
```bash
python manage.py showmigrations
python manage.py showmigrations app_name  # app específico
```

### **Reverter migração**
```bash
python manage.py migrate app_name 0001  # voltar para migração específica
python manage.py migrate app_name zero  # reverter todas
```

---

## 🏗️ **Estrutura do Projeto**

### **Criar novo app**
```bash
python manage.py startapp nome_do_app
```

### **Criar novo projeto** (comando inicial)
```bash
django-admin startproject nome_do_projeto
```

---

## 🗃️ **Dados e Fixtures**

### **Criar dump dos dados**
```bash
python manage.py dumpdata > dados.json
python manage.py dumpdata app_name > app_dados.json
python manage.py dumpdata app_name.ModelName > model_dados.json
```

### **Carregar dados (fixtures)**
```bash
python manage.py loaddata dados.json
```

---

## 🧹 **Limpeza e Manutenção**

### **Limpar sessões expiradas**
```bash
python manage.py clearsessions
```

### **Coletar arquivos estáticos**
```bash
python manage.py collectstatic
python manage.py collectstatic --noinput  # sem confirmação
```

### **Verificar estrutura do banco**
```bash
python manage.py dbshell  # acessar shell do banco
python manage.py sqlmigrate app_name 0001  # ver SQL da migração
```

---

## 🔧 **Shell e Debug**

### **Abrir shell Django**
```bash
python manage.py shell
```

### **Shell com imports automáticos**
```bash
python manage.py shell_plus  # precisa do django-extensions
```

### **Testar envio de email**
```bash
python manage.py sendtestemail admin@example.com
```

---

## 🧪 **Testes**

### **Executar todos os testes**
```bash
python manage.py test
```

### **Testar app específico**
```bash
python manage.py test app_name
```

### **Testar com verbosidade**
```bash
python manage.py test --verbosity=2
```

---

## 📦 **Extensões Úteis**

### **Django Extensions** (instalar: pip install django-extensions)
```bash
python manage.py show_urls  # listar todas as URLs
python manage.py shell_plus  # shell melhorado
python manage.py graph_models -a -o models.png  # gerar diagrama
python manage.py runserver_plus  # servidor com debugger
```

---

## 💡 **Dicas Importantes**

### **Verificar versão do Django**
```bash
python manage.py version
```

### **Ajuda para comandos**
```bash
python manage.py help
python manage.py help comando  # ajuda específica
```

### **Validar templates**
```bash
python manage.py check --deploy  # verificações de produção
```

---

## 🌐 **Comandos para Produção**

### **Coletar estáticos para produção**
```bash
python manage.py collectstatic --settings=projeto.settings.production
```

### **Executar com settings específico**
```bash
python manage.py runserver --settings=projeto.settings.development
``` 