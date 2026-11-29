from flask import Flask, jsonify, request
import re

app = Flask(__name__)


@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "creator": "RIDOY CODEX",
        "message": "telegram YouTube tiktok @riduu69x",
        "usage": "/api/calc?math=1+1",
        "examples": [
            "/api/calc?math=1+1",
            "/api/calc?math=2*2",
            "/api/calc?math=2x2",
            "/api/calc?math=20-5*2"
        ]
    })


@app.route('/api/calc', methods=['GET', 'POST'])
def calc_math():
    try:
        if request.method == 'POST':
            data = request.get_json(silent=True) or {}
            expr = str(data.get('math', '')).strip()
        else:
            # URL-এ unencoded '+' অনেক সময় ' ' (space) হয়ে আসে, তাই raw query বা args হ্যান্ডেল করা হচ্ছে
            raw_qs = request.query_string.decode('utf-8', errors='ignore')
            match = re.search(r'(?:^|&)math=([^&]*)', raw_qs)
            if match:
                from urllib.parse import unquote
                expr = unquote(match.group(1)).strip()
            else:
                expr = str(request.args.get('math', '')).strip()

        if not expr:
            return jsonify({
                "status": "error",
                "message": "Please provide 'math' parameter. Example: /api/calc?math=1+1"
            }), 400

        # সাধারণ চিহ্নগুলো Python অপারেটরে রূপান্তর
        clean_expr = expr.replace('×', '*').replace('x', '*').replace('X', '*')
        clean_expr = clean_expr.replace('÷', '/')

        # নিরাপত্তা চেক: শুধু সংখ্যা, দশমিক এবং (+ - * / ( ) .) অনুমোদিত
        if not re.fullmatch(r'[0-9+\-*/().\s]+', clean_expr):
            return jsonify({
                "status": "error",
                "message": "Invalid characters in math expression."
            }), 400

        # হিসাব করা
        result = eval(clean_expr, {"__builtins__": None}, {})

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return jsonify({
            "status": "success",
            "math": expr,
            "result": result
        })

    except ZeroDivisionError:
        return jsonify({
            "status": "error",
            "message": "Cannot divide by zero."
        }), 400
    except Exception:
        return jsonify({
            "status": "error",
            "message": "Invalid math expression."
        }), 400


if __name__ == '__main__':
    app.run(debug=True)
