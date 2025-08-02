from flask import Flask, render_template, request
import os

app = Flask(__name__)

# Zafiyetli dosya okuma fonksiyonu
def read_file_vulnerable(file_name):
    base_dir = "books/"
    file_path = os.path.join(base_dir, file_name)
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        return f"Dosya okunamadı: {str(e)}"

# Güvenli dosya okuma fonksiyonu
def read_file_safe(file_name):
    base_dir = "books/"
    # Dosya adında "../" veya mutlak yol olup olmadığını kontrol et
    if ".." in file_name or os.path.isabs(file_name):
        return "Geçersiz dosya adı!"
    file_path = os.path.abspath(os.path.join(base_dir, file_name))
    # Dosyanın yalnızca books dizininde olduğundan emin ol
    if not file_path.startswith(os.path.abspath(base_dir)):
        return "Erişim reddedildi!"
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        return f"Dosya okunamadı: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/view_file', methods=['POST'])
def view_file():
    file_name = request.form.get('file_name')
    if not file_name:
        return "Dosya adı belirtilmedi!", 400

    # Zafiyetli endpoint
    if request.form.get('mode') == 'vulnerable':
        content = read_file_vulnerable(file_name)
    else:
        # Güvenli endpoint
        content = read_file_safe(file_name)
    
    return render_template('index.html', content=content)

if __name__ == '__main__':
    app.run(debug=True)