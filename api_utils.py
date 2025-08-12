import requests
from requests.models import PreparedRequest

def fazer_requisicao_nova(url, metodo="GET", dados=None, token=None, params=None):
    headers = {
        "Content-Type": "application/json"
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        if metodo.upper() == "GET":
            if params:
                # Monta a URL manualmente para evitar problemas com encoding
                req = PreparedRequest()
                req.prepare_url(url, params)
                url = req.url
            resposta = requests.get(url, headers=headers)

        elif metodo.upper() == "POST":
            resposta = requests.post(url, headers=headers, json=dados)

        elif metodo.upper() == "PUT":
            resposta = requests.put(url, headers=headers, json=dados)

        elif metodo.upper() == "DELETE":
            resposta = requests.delete(url, headers=headers, json=dados)

        else:
            raise ValueError(f"Método HTTP não suportado: {metodo}")

        resposta.raise_for_status()  # Levanta exceção para erros HTTP

        # Tenta converter a resposta em JSON
        try:
            return resposta.json()
        except ValueError:
            return resposta.text  # Retorna texto puro se não for JSON

    except requests.RequestException as e:
        print(f"❌ Erro na requisição: {e}")
        return None