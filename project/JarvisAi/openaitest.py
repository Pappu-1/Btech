import os
import openai
from config import apikey

openai.api_key = apikey

response = openai.Completion.create(
  model="gpt-3.5-turbo",
  prompt="write an email to my boss for resignation?",
  temperature=0.7,
  max_tokens=256,
  top_p=1,
  frequency_penalty=0,
  presence_penalty=0
)
print(response)

'''
{
  "warning": "This model version is deprecated. Migrate before January 4, 2024 to avoid disruption of service. Learn more https://platform.openai.com/docs/deprecations",
  "id": "cmpl-80DsYWRe0Sjm9jquiPjtpHyjBIvEW",
  "object": "text_completion",
  "created": 1695064042,
  "model": "text-davinci-003",
  "choices": [
    {
      "text": "\n\nSubject: Resignation\n\nDear [Name of Boss],\n\nI am writing to inform you that I am resigning from my position as [position title] with [company name]. My last day with the company will be [date].\n\nI have enjoyed my time with [company name], but I have decided to move on to pursue other professional opportunities.\n\nThank you for the opportunity to work for such a great company and for the support you have provided me throughout my time here. I have gained much valuable knowledge and experience which I will take with me in my future endeavors.\n\nI am willing to do whatever is necessary to ensure a smooth transition. Please let me know if there is anything I can do to help.\n\nAgain, thank you for the opportunity and I wish you and the company the best of luck in the future.\n\nSincerely,\n[Your Name]",
      "index": 0,
      "logprobs": null,
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 9,
    "completion_tokens": 187,
    "total_tokens": 196
  }
}
'''