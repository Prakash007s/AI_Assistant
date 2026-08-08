import openai

class FridayBrain:

    def __init__(self, api_key):
        openai.api_key = api_key

    def think(self, user_input):
        """
        Sends user input to OpenAI and returns AI reply
        """

        try:
            completion = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are FRIDAY, a smart, calm AI assistant like Jarvis. Address the user as Tony."
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            )

            reply = completion["choices"][0]["message"]["content"]
            return reply

        except Exception as e:
            print("OpenAI Error:", e)
            return "Sorry Tony, I am having trouble thinking right now."