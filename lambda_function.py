import boto3
from markdownify import markdownify as md

s3 = boto3.client('s3')


def listar_html(bucket, prefix):
    """
    Lista todos arquivos .html dentro de um prefixo (pasta)
    """
    arquivos = []
    paginator = s3.get_paginator('list_objects_v2')

    for page in paginator.paginate(Bucket=bucket, Prefix=prefix):
        for obj in page.get('Contents', []):
            key = obj['Key']
            if key.endswith('.html'):
                arquivos.append(key)

    return arquivos


def processar_arquivo(bucket, key, output_prefix=None):
    """
    Processa um único arquivo
    """
    try:
        print(f"📄 Processando: {key}")

        # Ler HTML
        response = s3.get_object(Bucket=bucket, Key=key)
        html = response['Body'].read().decode('utf-8')

        # Converter
        markdown = md(html)

        # Definir destino
        if output_prefix:
            new_key = key.replace(key.split('/')[0], output_prefix, 1)
        else:
            new_key = key.replace('.html', '.md')

        # Garantir extensão .md
        new_key = new_key.replace('.html', '.md')

        # Salvar
        s3.put_object(
            Bucket=bucket,
            Key=new_key,
            Body=markdown.encode('utf-8'),
            ContentType='text/markdown'
        )

        print(f"✔ Salvo: {new_key}")

    except Exception as e:
        print(f"❌ Erro em {key}: {str(e)}")


def lambda_handler(event, context):
    """
    Evento esperado (exemplo):
    {
        "bucket": "meu-bucket",
        "prefix": "input/",
        "output_prefix": "output/"  # opcional
    }
    """

    bucket = event.get("bucket")
    prefix = event.get("prefix", "")
    output_prefix = event.get("output_prefix")  # opcional

    if not bucket:
        raise ValueError("❌ 'bucket' é obrigatório")

    print(f"🚀 Iniciando processamento")
    print(f"Bucket: {bucket}")
    print(f"Prefix: {prefix}")

    arquivos = listar_html(bucket, prefix)

    print(f"🔍 {len(arquivos)} arquivos encontrados")

    for key in arquivos:
        processar_arquivo(bucket, key, output_prefix)

    return {
        "statusCode": 200,
        "body": f"{len(arquivos)} arquivos processados"
    }
