# 🪄 HTML → Markdown Converter (AWS Lambda)

Este projeto implementa uma função **AWS Lambda** que processa arquivos HTML armazenados em um bucket S3, converte-os para Markdown e salva o resultado de volta no S3.

---

## 🚀 Funcionalidades

* 📥 Leitura de arquivos `.html` de uma pasta (prefixo) no S3
* 🔄 Conversão automática de HTML para Markdown
* 📤 Upload dos arquivos convertidos (`.md`) no S3
* 📁 Suporte a prefixo de saída opcional
* ⚡ Processamento em lote (batch)

---

## 🧠 Arquitetura

```
Input (S3 bucket/prefix)
        ↓
AWS Lambda
        ↓
Conversão HTML → Markdown
        ↓
Output (S3 bucket/prefix)
```

---

## 📦 Tecnologias utilizadas

* Python 3.10+
* boto3 (AWS SDK)
* markdownify

---

## 📁 Estrutura esperada no S3

```
s3://meu-bucket/
    input/
        arquivo1.html
        arquivo2.html
    output/
        arquivo1.md
        arquivo2.md
```

---

## ⚙️ Parâmetros de entrada da Lambda

A função espera um evento JSON com o seguinte formato:

```json
{
  "bucket": "meu-bucket",
  "prefix": "input/",
  "output_prefix": "output/" 
}
```

| Parâmetro     | Obrigatório | Descrição                              |
| ------------- | ----------- | -------------------------------------- |
| bucket        | ✅           | Nome do bucket S3                      |
| prefix        | ❌           | Caminho/pasta onde estão os HTML       |
| output_prefix | ❌           | Pasta de destino dos arquivos Markdown |

---

## 🧩 Como funciona

1. Lista todos os arquivos no S3 com base no `prefix`
2. Filtra arquivos `.html`
3. Lê o conteúdo de cada arquivo
4. Converte para Markdown usando `markdownify`
5. Salva o resultado no S3 com extensão `.md`

---

## 🛠 Instalação e Deploy

### 1. Instalar dependências

```bash
pip install markdownify -t .
```

---

### 2. Empacotar a Lambda

```bash
zip -r function.zip .
```

---

### 3. Criar função no AWS Lambda

* Runtime: Python 3.10+
* Handler: `lambda_function.lambda_handler`

---

### 4. Configurar permissões IAM

A role da Lambda precisa das seguintes permissões:

```json
{
  "Effect": "Allow",
  "Action": ["s3:ListBucket"],
  "Resource": "arn:aws:s3:::meu-bucket"
},
{
  "Effect": "Allow",
  "Action": ["s3:GetObject", "s3:PutObject"],
  "Resource": "arn:aws:s3:::meu-bucket/*"
}
```

---

## ▶️ Como executar

Você pode invocar a Lambda manualmente via:

* AWS Console
* AWS CLI
* SDK (boto3)

### Exemplo via AWS CLI

```bash
aws lambda invoke \
  --function-name minha-lambda \
  --payload '{"bucket":"meu-bucket","prefix":"input/","output_prefix":"output/"}' \
  response.json
```

---

## ⚠️ Limitações

* ⏱ Tempo máximo de execução: ~15 minutos
* 📦 Pode não escalar bem para milhares de arquivos grandes
* 💾 Consumo de memória pode crescer com arquivos grandes

---

## 🚀 Melhorias futuras

* 🔁 Processamento distribuído com SQS
* 🧠 Orquestração com Step Functions
* ⚡ Paralelismo interno com ThreadPool
* 🐳 Deploy via container (Docker)
* 📊 Monitoramento com CloudWatch

---

## 🧪 Testes locais (opcional)

Você pode adaptar o código para rodar localmente passando parâmetros diretamente:

```python
event = {
    "bucket": "meu-bucket",
    "prefix": "input/",
    "output_prefix": "output/"
}

lambda_handler(event, None)
```

---

## 📄 Licença

MIT

---

## 🤝 Contribuição

Pull requests são bem-vindos!
Sinta-se à vontade para abrir issues ou sugerir melhorias.

---

## 💡 Autor

Projeto criado para automação de conversão de conteúdo HTML → Markdown em escala usando AWS.

---
