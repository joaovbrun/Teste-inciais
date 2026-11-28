"""Nomes e bandeiras dos aeroportos usados nos alertas."""

AEROPORTOS = {
    "GRU": ("São Paulo", "🇧🇷"), "POA": ("Porto Alegre", "🇧🇷"), "GIG": ("Rio de Janeiro", "🇧🇷"),
    "VCP": ("Campinas", "🇧🇷"), "BSB": ("Brasília", "🇧🇷"), "FLN": ("Florianópolis", "🇧🇷"),
    "LIS": ("Lisboa", "🇵🇹"), "OPO": ("Porto", "🇵🇹"), "MAD": ("Madri", "🇪🇸"), "BCN": ("Barcelona", "🇪🇸"),
    "CDG": ("Paris", "🇫🇷"), "ORY": ("Paris", "🇫🇷"), "FCO": ("Roma", "🇮🇹"), "MXP": ("Milão", "🇮🇹"),
    "AMS": ("Amsterdã", "🇳🇱"), "FRA": ("Frankfurt", "🇩🇪"), "MUC": ("Munique", "🇩🇪"),
    "LHR": ("Londres", "🇬🇧"), "GVA": ("Genebra", "🇨🇭"), "ZRH": ("Zurique", "🇨🇭"),
    "MIA": ("Miami", "🇺🇸"), "MCO": ("Orlando", "🇺🇸"), "JFK": ("Nova York", "🇺🇸"),
    "EWR": ("Nova York", "🇺🇸"), "BOS": ("Boston", "🇺🇸"), "LAX": ("Los Angeles", "🇺🇸"),
    "ORD": ("Chicago", "🇺🇸"), "ATL": ("Atlanta", "🇺🇸"), "IAH": ("Houston", "🇺🇸"),
    "DFW": ("Dallas", "🇺🇸"),
}

PROGRAMAS = {
    "qatar_avios": "Qatar Avios", "smiles": "Smiles", "latam_pass": "LATAM Pass",
    "azul": "Azul Fidelidade", "flying_blue": "Flying Blue", "aadvantage": "AAdvantage",
    "demo": "Demo",
}

CABINES = {"economy": "ECONÔMICA", "premium": "PREMIUM ECONOMY", "business": "EXECUTIVA", "first": "PRIMEIRA"}

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]
MESES_CURTOS = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]


def cidade(iata: str) -> str:
    return AEROPORTOS.get(iata, (iata, ""))[0]


def bandeira(iata: str) -> str:
    return AEROPORTOS.get(iata, ("", ""))[1]


def nome_programa(p: str) -> str:
    return PROGRAMAS.get(p, p)


def tag_programa(p: str) -> str:
    return nome_programa(p).replace(" ", "")
