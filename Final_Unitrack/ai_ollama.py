import json
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

# يوسف عدّل هنا: استيراد بيانات قاعدة البيانات
from Backend.ai_database import get_ai_database_context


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

            # يوسف عدّل هنا: جلب بيانات قاعدة البيانات
            database_context = get_ai_database_context()

            # يوسف عدّل هنا: تعليمات المساعد الأكاديمي
            system_message = {
                "role": "system",
                "content": (
                    "You are UniTrack AI, an academic assistant. "
                    "Answer the user's questions using the database information below. "
                    "The database contains student IDs, names, courses, assessments, "
                    "and grades. Match students using their student IDs. "
                    "Never invent or guess academic information. "
                    "If information is missing, clearly say it is unavailable. "
                    "Answer in the same language used by the user.\n\n"
                    "DATABASE INFORMATION:\n" + database_context
                ),
            }

            # يوسف عدّل هنا: وضع System Message قبل رسائل المحادثة
            chat_messages = [system_message] + messages

            data = {"model": self.model, "messages": chat_messages, "stream": False}

            request = Request(
                url,
                data=json.dumps(data, ensure_ascii=False).encode("utf-8"),
                headers={"Content-Type": "application/json; charset=utf-8"},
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
