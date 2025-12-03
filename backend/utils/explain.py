import os 
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY","")

def short_explain(finding_text, source=None,confidence=None):
    # If no API key, return simple explanation
    if not OPENAI_API_KEY:
        conf = f"{confidence:.2f}" if confidence is not None else "N/A"
        s = f"This finding is based on source: {source or 'bundled data'} and has confidence {conf}. It highlights the relationship discovered by the model and suggests the top features driving predictions."
        return s
    # Optionally: call OpenAI to produce a 40-80 word explanation (keep few tokens).
    try:
        import openai
        openai.api_key = OPENAI_API_KEY
        prompt = f"Explain the following finding in simple terms (40-80 words). Source: {source or 'bundled data'}. Confidence: {confidence:.2f if confidence is not None else 'N/A'}. Finding: {finding_text}"
        resp = openai.ChatCompletion.create(model="gpt-4o-mini", messages=[{"role":"user","content":prompt}], max_tokens=70, temperature=0.2)
        return resp.choices[0].message.content.strip()
    except Exception as e:
        return "Explanation generation failed; using fallback template."
