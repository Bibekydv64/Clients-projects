from flask import Flask 
from app import CreateApp


app = CreateApp()

# print(app.url_map)
if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5001, debug=False)














