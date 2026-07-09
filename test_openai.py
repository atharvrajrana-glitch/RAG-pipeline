# from groq import Groq
# from dotenv import load_dotenv
# from pydantic import BaseModel
# import time
# import json
# load_dotenv()

# client = Groq()

# # class Llmq(BaseModel):
# #     defination: str
# #     summary: str

# # response = client.chat.completions.create(
# #     model="llama-3.1-8b-instant",
# #     messages=[
# #         {"role": "user", "content": "Hello, what is Groq?"}
# #     ],
# #     stream=True
# #     temperature=0.2,
# #     max_tokens=200
# # )

# # print(response.choices[0].message.content)
# # messages = [{"role": "system", "content": "You are a helpful assistant. Always respond ONLY in valid JSON. Do not add any explanation or extra text."}]
# # while True:
# #     user = input("you> ")
# #     if user.strip() in {"quit","exit"}: break
# # messages = [
# #         {
# #             "role":"system",
# #             "content":"""You are the ai assistant with tools.
# #                         You are NOT allowed to answer directly.
# #                        Available tools:
# #                        1.get_weather(city)
# #                        2.get_time(city)
# #                        Always respond in valid JSON fromat only.
# #                        Never return text or explanation.

# #                        output must be JSON.
# #                                                 {
# #                         "tool": "get_weather",
# #                         "arguments": {
# #                             "city": "string"
# #                         }
# #                         }
# #                        Rules:
# #                        - Never return real weather data yourself
# #                        """
# #         },
# #         {
# #             "role":"user","content":"what's the weather in Delhi?"
            
# #         },
# #     ]
    

# # resp = client.chat.completions.create(
# #         model="llama-3.1-8b-instant",
# #         messages=messages,
# #         response_format={"type":"json_object"}
# # )
    
# # def get_weather(city):
# #     return {
# #         "temperature": 28,
# #         "humidity": 55,
# #         "status": "Sunny"
# #     }
    
# # def get_time(city):
# #     return "10:30 PM"

# # reply = json.loads(resp.choices[0].message.content)
# # tool = reply.get("tool")
# # if tool == "get_weather":
# #     output = reply["arguments"]["city"]
# #     tool_output = get_weather(output)
# #     print(tool_output)

# #     messages.append({
# #       "role": "assistant",
# #       "content": str(tool_output)
# #     })

# #     messages.append({
# #      "role": "user",
# #      "content": f"Tool result: {tool_output}"
# #      })

#     # print("bot> ",reply)

#     # # for chunk in resp:
#     # #     delta = chunk.choices[0].delta.content
#     # #     if delta:
#     # #         print(delta,end="",flush=True)
#     # #         time.sleep(0.01)

#     # messages.append({"role":"assistant","content":reply})

#     # print("Input tokens:" ,resp.usage.prompt_tokens)
#     # print("Ouput tokens:", resp.usage.completion_tokens)
#     # print("total:",resp.usage.total_tokens)
  
# response = client.chat.completions.create(
#      model="llama-3.1-8b-instant",
#      messages=[
#          {
#           "role":"system", "content": """Act as the Expert text analysis, you take raw text as the input and give me the understanding in the output as JSON format.

#                                     output must be JSON
#                                     {
#                                     "topic":"String",
#                                     "definition":"String",
#                                     "summary":"String,
#                                     "key_points": [],
#                                     "intent_of_text": ""
#                                     }
#                                  """
#        },

#         {"role": "user", "content": """The iPhone is a line of smartphones developed and marketed by Apple that run iOS, the company's own mobile operating system. The first-generation iPhone was announced by then–Apple CEO and co-founder Steve Jobs on January 9, 2007, at Macworld 2007, and launched later that year. Since then, Apple has annually released new iPhone models and iOS versions; the latest
#          models are the iPhone 17, the higher-end iPhone 17 Pro and 17 Pro Max, the thinner iPhone Air, and the entry-level iPhone 17e. As of July 2025, more than 3 billion iPhones have been sold. Apple has been the largest vendor of mobile phones since 2023."""},
#          {
#             "role":"assistant"
#          },
#      ],
#      temperature=0.2,
#      max_tokens=500
#  )
# print(response.choices[0].message.content)
