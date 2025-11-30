from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/resume')
def resume():
    return render_template('resume.html')

import os

@app.route('/gallery')
def gallery():
    # Define paths
    base_gallery_path = os.path.join(app.static_folder, 'images', 'gallery')
    style_ai_base = os.path.join(base_gallery_path, 'style_ai')
    todo_app_path = os.path.join(base_gallery_path, 'todo_app')

    # Helper to get images
    def get_images(path):
        if os.path.exists(path):
            return [f for f in os.listdir(path) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]
        return []

    # STYLE AI Modules
    style_ai_modules = {
        'Admin Module': get_images(os.path.join(style_ai_base, 'admin')),
        'User Module': get_images(os.path.join(style_ai_base, 'user')),
        'Expert Module': get_images(os.path.join(style_ai_base, 'expert')),
        'Shop Module': get_images(os.path.join(style_ai_base, 'shop')),
        'Public Module': get_images(os.path.join(style_ai_base, 'public'))
    }

    todo_app_images = get_images(todo_app_path)

    return render_template('gallery.html', style_ai_modules=style_ai_modules, todo_app_images=todo_app_images)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True, port=5001)
