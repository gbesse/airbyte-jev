# airbyte-jev

## Français

Transformateur de flux Airbyte Protocol JSONL avec conservation des messages STATE.

Exécutez la commande ci-dessous entre les flux source et destination. C’est un processus compagnon, pas un plugin installé dans la plateforme Airbyte.

## English

Airbyte Protocol JSONL stream transformer preserving STATE messages.

Run `python airbyte_jev.py --field review --question "Does this review recommend the movie?" < source.jsonl > classified.jsonl`. Insert this process between your source and destination protocol streams. This is a sidecar, not an installed Airbyte platform plugin.

## Español

Transformador de flujo Airbyte Protocol JSONL que conserva los mensajes STATE.

Ejecute el comando entre los flujos de origen y destino. Es un proceso acompañante, no un plugin instalado en la plataforma Airbyte.

## Contract / Contrat / Contrato

`yes`, `no`, `review`, `failure`; threshold default `0.8`. `review` is a real undecided state. Empty or oversized input becomes `review`; transport or invalid-response errors become `failure`. The shared client caps input at 32 KiB, response at 100 KiB, timeout at 10 s and calls at 10,000 per process; YAML templates enforce their own input and response bounds. No raw input is logged by this project. User data goes to the TypeSafe Jev API.

FR : `review` exige une revue humaine ; `failure` signale une erreur. Le contenu est envoyé à l’API TypeSafe Jev.

ES: `review` requiere revisión humana; `failure` indica un error. El contenido se envía a la API TypeSafe Jev.

## TLS / TLS / TLS

FR : si votre installation Python ne trouve pas les certificats racines, définissez `SSL_CERT_FILE` vers un bundle CA valide (par exemple `certifi.where()`). Ne désactivez pas la vérification TLS.

EN: if Python cannot find root certificates, set `SSL_CERT_FILE` to a valid CA bundle (for example `certifi.where()`). Keep TLS verification enabled.

ES: si Python no encuentra los certificados raíz, defina `SSL_CERT_FILE` con un paquete CA válido (por ejemplo `certifi.where()`). Mantenga activa la verificación TLS.

## Development / Développement / Desarrollo

`python -m unittest discover -p "test_*.py" -v`

Platform / Plateforme / Plataforma: [Airbyte documentation](https://docs.airbyte.com/platform/understanding-airbyte/airbyte-protocol).

MIT license. Community project; not an official Airbyte integration.


## Mise à jour / Update / Actualización

Le flux ignore les séparateurs vides et vérifie une limite de 1 Mo UTF-8 par message avant le décodage JSON.

Skip empty stream separators and bound each message to 1 MB of UTF-8 before JSON decoding.

Omitir separadores vacíos y limitar cada mensaje a 1 MB de UTF-8 antes de decodificar JSON.
