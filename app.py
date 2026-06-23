from flask import Flask, render_template, request

app = Flask(__name__)

def split_sentences(text):
    text = text.replace("\r", " ").replace("\n", " ")
    for mark in [".", "?", "!", "다.", "요."]:
        text = text.replace(mark, mark + "|")
    sentences = [s.strip() for s in text.split("|") if s.strip()]
    return sentences

def make_summary(text):
    sentences = split_sentences(text)
    if not sentences:
        return "입력된 내용이 없습니다."
    selected = sentences[:3]
    return "핵심 요약:\n" + "\n".join(f"- {s}" for s in selected)

def make_script(text):
    sentences = split_sentences(text)
    if not sentences:
        return "입력된 내용이 없습니다."

    result = []
    result.append("안녕하세요. 지금부터 입력한 자료를 바탕으로 발표를 시작하겠습니다.")
    result.append("")
    result.append("먼저 이 자료의 핵심 내용을 간단히 설명드리겠습니다.")

    for idx, sentence in enumerate(sentences[:6], 1):
        result.append(f"{idx}번째로, {sentence}")

    result.append("")
    result.append("정리하면, 이 자료는 위와 같은 내용을 중심으로 이해할 수 있습니다.")
    result.append("이상으로 발표를 마치겠습니다. 감사합니다.")
    return "\n".join(result)

def make_report(text):
    sentences = split_sentences(text)
    if not sentences:
        return "입력된 내용이 없습니다."

    intro = "본 보고서는 입력된 자료의 핵심 내용을 바탕으로 주요 내용을 정리하는 것을 목적으로 한다."
    body = " ".join(sentences[:7])
    conclusion = "결론적으로, 위 내용은 주제의 핵심 개념과 흐름을 이해하는 데 중요한 자료라고 할 수 있다."

    return f"1. 서론\n{intro}\n\n2. 본론\n{body}\n\n3. 결론\n{conclusion}"

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    input_text = ""
    mode = "summary"

    if request.method == "POST":
        input_text = request.form.get("content", "")
        mode = request.form.get("mode", "summary")

        if mode == "summary":
            result = make_summary(input_text)
        elif mode == "script":
            result = make_script(input_text)
        elif mode == "report":
            result = make_report(input_text)
        else:
            result = "올바른 형식을 선택해주세요."

    return render_template("index.html", result=result, input_text=input_text, mode=mode)

if __name__ == "__main__":
    app.run(debug=True)