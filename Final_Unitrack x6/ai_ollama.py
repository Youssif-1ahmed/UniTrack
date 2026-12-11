import json
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError


class Ollama:

    def __init__(self, model="llama3.2:3b"):
        self.base_url = "http://localhost:11434"
        self.model = model

    def connection(self):
        try:
            url = self.base_url + "/api/tags"
            response = urlopen(url, timeout=5)
            return response.status == 200

        except URLError:
            return False

    def chat(self, messages):
        try:
            url = self.base_url + "/api/chat"

            data = {"model": self.model, "messages": messages, "stream": False}

            request = Request(
                url,
                data=json.dumps(data).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )

            with urlopen(request, timeout=300) as response:
                raw_response = response.read().decode("utf-8")

            result = json.loads(raw_response)

            return result["message"]["content"]

        except HTTPError as error:
            return f"Ollama HTTP Error: {error.code}"

        except URLError:
            return "Cannot connect to Ollama. Check if the server is running."

        except json.JSONDecodeError:
            try:
                answer = ""

                for line in raw_response.strip().splitlines():
                    if line.strip():
                        result = json.loads(line)
                        answer += result.get("message", {}).get("content", "")

                return answer

            except Exception as error:
                return f"JSON Parsing Error: {error}"

        except Exception as error:
            return f"Unexpected Error: {error}"
