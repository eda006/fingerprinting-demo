from flask import *

app = Flask(__name__)
@app.route("/")
def main():
    ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    user_agent = request.headers.get('User-Agent')
    http_accept = request.environ["HTTP_ACCEPT"]
    return(render_template("fingerprint demo.html", ip_address = ip, user_agent = user_agent, http_accept = http_accept))

if __name__=="__main__":
    app.run()
