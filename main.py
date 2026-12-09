import os

TEXT = (
    "Day 1: pick dentists within 20 miles. Your agent pulls 100 practices "
    "from Google Maps with under 4.3 stars or no after-hours answer, plus "
    "each owner's name and email. Day 2: it sends 100 short emails: 'I text "
    "back your missed calls in 30 seconds. $250 one-off setup, no monthly "
    "fee.' Day 3-4: answer every reply within an hour; the agent builds each "
    "buyer's text-back flow on Twilio's free trial. Day 5: send a Stripe "
    "link, $125 upfront before install, $125 on go-live. Close 4 of 100 (a "
    "4% close rate) = $1,000. Stripe takes 2.9% + 30c a payment, about $30 "
    "total, so close a 5th and you clear $1,000 after fees. Cost to start: "
    "$0. Stripe pays out in 2 business days, so Day 5 sales land by Day 7. "
    "First action today: list 20 dentists near you."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= 900, f"entry length {len(TEXT)} out of 1-900 range"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
