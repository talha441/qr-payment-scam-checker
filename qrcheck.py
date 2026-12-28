#!/usr/bin/env python3
import argparse,json,re,sys
def analyze(payload):
    low=payload.lower();score=0;reasons=[]
    if re.search(r"https?://",low):score+=35;reasons.append("QR contains a website link, not a plain payment payload")
    if any(w in low for w in ["otp","pin","password","verify","login"]):score+=35;reasons.append("QR text mentions OTP/PIN/login")
    if re.search(r"\b01[3-9]\d{8}\b",payload):score+=20;reasons.append("Contains a personal mobile number — confirm it is really the merchant")
    if any(w in low for w in ["free","prize","cashback","bonus","পুরস্কার"]):score+=20;reasons.append("Prize/cashback bait in QR payload")
    amounts=re.findall(r"(?:amount|amt|tk|bdt)[=:\s]*(\d+)",low)
    if amounts:reasons.append("Preset amount found: "+amounts[0])
    if not any(w in low for w in ["bkash","nagad","rocket","merchant","pay"]):score+=10;reasons.append("No recognisable payment brand/merchant marker")
    return {"score":min(100,score),"level":"High risk — do not pay" if score>=60 else "Suspicious" if score>=30 else "Lower risk","reasons":reasons or ["No obvious QR scam signals. Still confirm merchant name in the app before PIN."]}
def main():
    a=argparse.ArgumentParser();a.add_argument("payload",nargs="+");x=a.parse_args();print(json.dumps(analyze(" ".join(x.payload)),indent=2));return 0
if __name__=="__main__":sys.exit(main())
