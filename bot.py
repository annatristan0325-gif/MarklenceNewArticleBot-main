import openai, requests, schedule, time, smtplib  # pyright: ignore[reportMissingImports]
from discord_webhook import DiscordWebhook  # pyright: ignore[reportMissingImports]
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import *

openai.api_key = OPENAI_API_KEY


# ---------------------------
# 1️⃣ Fetch AI & Competitor News
# ---------------------------
def fetch_news(query, count=5):
    """Fetch news articles for a given query."""
    url = f"https://newsapi.org/v2/everything?q={query}&language=en&sortBy=publishedAt&pageSize={count}&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    data = response.json()
    return data.get("articles", [])


# ---------------------------
# 2️⃣ Summarize Using GPT
# ---------------------------
def summarize_content(title, description):
    """Use GPT to summarize a single article."""
    content = f"{title}\n{description}"
    summary = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a research analyst. Summarize this clearly for a business audience."},
            {"role": "user", "content": content}
        ]
    )["choices"][0]["message"]["content"]
    return summary


def summarize_articles(articles, header):
    """Summarize a list of articles."""
    if not articles:
        return f"### {header}\n_No recent news found._\n"

    summaries = [f"### {header}\n"]
    for article in articles:
        title = article.get('title', 'Untitled')
        description = article.get('description', '')
        url = article.get('url', '')
        summary = summarize_content(title, description)
        summaries.append(f"**{title}**\n{summary}\n🔗 {url}\n")
    return "\n".join(summaries)


# ---------------------------
# 3️⃣ Build Full Report
# ---------------------------
def build_report():
    """Build full report with AI + competitor news."""
    report_sections = []

    # General AI updates
    ai_articles = fetch_news("artificial intelligence OR machine learning OR AI startups")
    report_sections.append(summarize_articles(ai_articles, "🧠 General AI & Industry News"))

    # Competitor updates
    for company in COMPETITORS:
        articles = fetch_news(company)
        report_sections.append(summarize_articles(articles, f"🏢 {company} Updates"))

    report = "\n\n".join(report_sections)
    return report


# ---------------------------
# 4️⃣ Email Report
# ---------------------------
def send_email(report):
    msg = MIMEMultipart()
    msg["From"] = EMAIL_USER
    msg["To"] = "team@yourcompany.com"
    msg["Subject"] = "🧠 Daily AI + Competitor Intelligence Report"
    msg.attach(MIMEText(report, "plain"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)
    print("✅ Email sent to team!")


# ---------------------------
# 5️⃣ Post to Discord
# ---------------------------
def post_to_discord(report):
    webhook = DiscordWebhook(url=DISCORD_WEBHOOK_URL, content=report[:1900])  # Discord limit
    webhook.execute()
    print("✅ Report posted to Discord!")


# ---------------------------
# 6️⃣ Update Website
# ---------------------------
def update_website(report):
    payload = {"content": report, "api_key": WEBSITE_API_KEY}
    response = requests.post(WEBSITE_API_URL, json=payload)
    if response.status_code == 200:
        print("✅ Report posted to website!")
    else:
        print("❌ Website post failed:", response.text)


# ---------------------------
# 7️⃣ Orchestrator
# ---------------------------
def main():
    print("🚀 Running AI Research + Competitor Bot...")
    report = build_report()
    send_email(report)
    post_to_discord(report)
    update_website(report)
    print("🎯 Daily report completed!")


# Schedule every morning at 8:00
schedule.every().day.at("08:00").do(main)

if __name__ == "__main__":
    try:
        print("🤖 Bot is running. Press Ctrl+C to stop.")
        while True:
            schedule.run_pending()
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n👋 Bot stopped gracefully. Goodbye!")