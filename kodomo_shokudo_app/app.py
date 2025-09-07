import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

# Flaskアプリケーションの初期化
app = Flask(__name__)

# 画像のアップロード先フォルダを指定
UPLOAD_FOLDER = 'static/uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# アップロードされた献立情報を保存するためのリスト
# (サーバーを再起動すると消える一時的な保存場所です)
menu_data = []

# アップロードされる拡張子の制限
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# トップページ (/) にアクセスがあったときの処理
@app.route('/')
def index():
    # index.html を表示する
    return render_template('index.html')

# 献立一覧ページ (/menu) にアクセスがあったときの処理
@app.route('/menu')
def menu_list():
    # menu.html を表示し、保存されている献立データを渡す
    return render_template('menu.html', menus=menu_data)

# /upload にフォームからデータが送られてきたときの処理
@app.route('/upload', methods=['POST'])
def upload_file():
    if request.method == 'POST':
        menu_name = request.form['menu_name']
        description = request.form['description']

        if 'photo' not in request.files:
            return redirect(request.url)
        
        file = request.files['photo']

        if file.filename != '' and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

            # 新しい献立情報を辞書として作成
            new_menu = {
                "name": menu_name,
                "description": description,
                "image_filename": filename
            }
            # リストの先頭に追加して、新しいものが上に来るようにする
            menu_data.insert(0, new_menu)

            # アップロード完了後は、作成した一覧ページに移動する
            return redirect(url_for('menu_list'))

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)