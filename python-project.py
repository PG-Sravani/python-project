import requests
from twilio.rest import Client
STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"
Account_sid="ACa69b7bd70353fe2bf2d454b5878d63d4"
Auth_token="7b1997e292b26f77747f77c89da9b4fe"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
NEWS_API="4108cc0538c44dc2afd72338fc3139b0"
STOCK_API="OUROXIOCXGW6HTAG"
account_sid = Account_sid
auth_token =Auth_token

    ## STEP 1: Use https://www.alphavantage.co/documentation/#daily
# When stock price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").

#TODO 1. - Get yesterday's closing stock price. Hint: You can perform list comprehensions on Python dictionaries. e.g. [new_value for (key, value) in dictionary.items()]
stock_parameters={
        "function":"TIME_SERIES_DAILY",
        "symbol":STOCK_NAME,
        "apikey":STOCK_API,
}
response=requests.get(STOCK_ENDPOINT, params=stock_parameters, verify=False)
#ssl.SSLCertVerificationError: certificate verify failed so should write verify=False
#“You told me NOT to verify SSL certificates (verify=False), so I’m just warning you.”
response.raise_for_status()
closing_price=response.json()["Time Series (Daily)"]
data_list=[value for (key,value) in closing_price.items()]
yesterday_closing_price=data_list[0]["4. close"]
print(yesterday_closing_price)


#TODO 2. - Get the day before yesterday's closing stock price
day_before_yesterday_closing_price=data_list[1]["4. close"]
print(day_before_yesterday_closing_price)

#TODO 3. - Find the positive difference between 1 and 2. e.g. 40 - 20 = -20, but the positive difference is 20. Hint: https://www.w3schools.com/python/ref_func_abs.asp
difference=float(yesterday_closing_price)-float(day_before_yesterday_closing_price)
updown=""
if difference>0:
        updown="🔺"
else:
        updown="🔻"

#TODO 4. - Work out the percentage difference in price between closing price yesterday and closing price the day before yesterday.
diff_percentage=round((difference/float(yesterday_closing_price))*100)
#JSON stores numbers as strings when they are inside quotes.
print(diff_percentage)

#TODO 5. - If TODO4 percentage is greater than 5 then print("Get News").
if abs(diff_percentage) >5:
        print("Get news")
    ## STEP 2: https://newsapi.org/ 
    # Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME. 

#TODO 6. - Instead of printing ("Get News"), use the News API to get articles related to the COMPANY_NAME.
if diff_percentage <5:
        news_parameters={
            "apiKey":NEWS_API,
            "qInTitle":COMPANY_NAME,

        }
        news_response=requests.get(NEWS_ENDPOINT, params=news_parameters, verify=False)
        articles=news_response.json()["articles"]
        print(articles)
#TODO 7. - Use Python slice operator to create a list that contains the first 3 articles. Hint: https://stackoverflow.com/questions/509211/understanding-slice-notation
first_3_articles=articles[:3]  #from 0 to 3-1
print(first_3_articles)

    ## STEP 3: Use twilio.com/docs/sms/quickstart/python
    #to send a separate message with each article's title and description to your phone number. 

#TODO 8. - Create a new list of the first 3 article's headline and description using list comprehension.


formatted_3_articles = [
    f"{STOCK_NAME}:{updown}{diff_percentage}%\n"
    f"Headline: {article['title']}\n"
    f"Brief: {article['description']}"
    for article in first_3_articles
]

#TODO 9. - Send each article as a separate message via Twilio. 

client = Client(account_sid,auth_token)

for article in formatted_3_articles:
        message = client.messages.create(
            body=article,
            from_="+17166213688",
            to="+919490857200",
)

print(message.body)

#Optional TODO: Format the message like this: 
# """
# TSLA: 🔺2%
# Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?.
# Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
# or
# "TSLA: 🔻5%
# Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?.
# Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
# """

