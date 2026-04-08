# # # -*- coding: utf-8 -*-
# # """
# # Created on Mon Sep 15 11:46:51 2025
# #
# # @author: mathu
# # """
# #
# # import openai
# #
# # # Set your API key
# # openai.api_key = "YOUR_API_KEY"
# #
# # def diabetes_chatbot():
# #     print("🤖 Diabetes Assistant: Hi! I can answer questions about diabetes. Type 'quit' to exit.\n")
# #
# #     while True:
# #         user_input = input("You: ")
# #
# #         if user_input.lower() == "quit":
# #             print("🤖 Diabetes Assistant: Take care of your health! 👋")
# #             break
# #
# #         # Query OpenAI API
# #         response = openai.ChatCompletion.create(
# #             model="gpt-3.5-turbo",   # or gpt-4
# #             messages=[
# #                 {"role": "system", "content":
# #                  "You are a friendly chatbot for diabetic patients. "
# #                  "Provide educational answers, diet and exercise tips, "
# #                  "but do NOT give medical prescriptions. Always remind them to consult a doctor."},
# #                 {"role": "user", "content": user_input}
# #             ]
# #         )
# #
# #         reply = response["choices"][0]["message"]["content"]
# #         print(f"🤖 Diabetes Assistant: {reply}\n")
# #
# # # Run the chatbot
# # diabetes_chatbot()
# from google import genai
# from google.genai import types
#
# client = genai.Client(api_key="AIzaSyCf163sdetDZkgrTPX8Cf0KAxSjYPGmqw0")
#
# def diabetes_chatbot():
#     print("🤖 Diabetes Assistant: Hi! I can answer questions about diabetes. Type 'quit' to exit.\n")
#
#     while True:
#         user_input = input("You: ")
#
#         if user_input.lower() == "quit":
#             print("🤖 Diabetes Assistant: Take care of your health! 👋")
#             break
#
#         # Query OpenAI API
#         # response = client.models.generate_content(
#         #     model="gemini-2.5-flash",
#         #     contents=[
#         #         types.Content(
#         #             role="system",
#         #             parts=[types.Part.from_text(
#         #                 "You are a friendly chatbot for diabetic patients. "
#         #                 "Provide educational answers, diet and exercise tips, "
#         #                 "but do NOT give medical prescriptions. "
#         #                 "Always remind them to consult a doctor."
#         #             )]
#         #         ),
#         #         types.Content(
#         #             role="user",
#         #             parts=[types.Part.from_text(user_input)]
#         #         )
#         #     ],
#         #     config=types.GenerateContentConfig(
#         #         thinking_config=types.ThinkingConfig(thinking_budget=0)
#         #     )
#         # )
#         system_content = types.Content(
#             role="system",
#             parts=[types.TextPart(
#                 text="You are a friendly chatbot for diabetic patients. "
#                      "Provide educational answers, diet and exercise tips, "
#                      "but do NOT give medical prescriptions. "
#                      "Always remind them to consult a doctor."
#             )]
#         )
#
#         user_content = types.Content(
#             role="user",
#             parts=[types.TextPart(text=user_input)]
#         )
#         response = client.models.generate_content(
#             model="gemini-2.5-flash",
#             contents=[system_content, user_content],
#             config=types.GenerateContentConfig(
#                 thinking_config=types.ThinkingConfig(thinking_budget=0)
#             )
#         )
#
#         reply = response.candidates[0].content.parts[0].text
#
#         print(f"🤖 Diabetes Assistant: {reply}\n")
# diabetes_chatbot()
import tensorflow as tf

print("TF version:", tf.__version__)
print("GPUs detected:", tf.config.list_physical_devices('GPU'))
