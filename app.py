from flask import Flask,render_template,request
from groq import Groq

app=Flask(__name__)


@app.route("/")
def test():
    '''
    Home Page
    '''
    return render_template("home.html")


@app.route("/go")
def logic():
    '''
    GenAI logic
    '''
    qu=request.args.get('u')
    print('my data!!!!!!!!!!!!!!!!!!!!!!!',qu)
    client = Groq()
    print('------------------------------------')
    print(qu,client)
    chat_completion = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": qu}
    ]
    )
    re=chat_completion.choices[0].message.content
    return "<body bgcolor='green' text='yellow'><h1>the answer is {} </h1></body>".format(re)


if __name__=='__main__':
    app.run(debug=True)


