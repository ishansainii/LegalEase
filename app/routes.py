from flask import Blueprint, render_template, request, redirect, url_for, current_app, jsonify
from flask_wtf import FlaskForm
from wtforms import FileField, SubmitField
from wtforms.validators import InputRequired
from werkzeug.utils import secure_filename
import os
from gtts import gTTS
from app.utils import process_uploaded_file
from app.models import model_manager

bp = Blueprint('main', __name__)

class UploadFileForm(FlaskForm):
    file = FileField("File", validators=[InputRequired()])
    submit = SubmitField("Upload File")

@bp.route('/')
def index():
    return render_template('index.html')

@bp.route('/page2', methods=['GET', "POST"])
def page2():
    form = UploadFileForm()
    input_text = request.args.get('input_text', '')

    if form.validate_on_submit():
        file = form.file.data
        filename = secure_filename(file.filename)
        file_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        
        # Ensure upload directory exists
        os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
        
        file.save(file_path)

        # Process file
        try:
            content = process_uploaded_file(file_path, filename)
            generated_summary = model_manager.summarize_text(content)
            return redirect(url_for('main.page2', input_text=generated_summary))
        except Exception as e:
            # In a real app, verify strict error handling, maybe flash a message
            print(f"Error processing file: {e}")
            return redirect(url_for('main.page2', input_text="Error processing file"))
    
    return render_template('page2.html', form_=form, input_text=input_text)

@bp.route('/process_summary', methods=['POST'])
def process_summary():
    input_text = request.form.get('input_text') or next(request.form.values()) # Fallback for flexibility
    if input_text:
        generated_summary = model_manager.summarize_text(input_text)
        return redirect(url_for('main.page2', input_text=generated_summary))
    return redirect(url_for('main.page2'))

@bp.route('/text2audio', methods=['POST'])
def text_to_audio():
    text = request.form.get('text_data')
    if text:
        filename = 'summary_english.mp3'
        save_path = os.path.join('app/static', filename)
        try:
            tts = gTTS(text=text, lang='en')
            tts.save(save_path)
            return redirect(url_for('main.play_audio', filename=filename))
        except Exception as e:
            print(f"Audio generation error: {e}")
            return "Error generating audio", 500
    return "No text provided", 400

@bp.route('/play_audio/<filename>')
def play_audio(filename):
    return render_template('play_audio.html', filename=filename)

@bp.route('/translate', methods=['POST'])
def translate():
    input_text = request.form.get('input_text') or next(request.form.values())
    if input_text:
        translated_text = model_manager.translate_text(input_text)
        return redirect(url_for('main.page2', input_text=translated_text))
    return redirect(url_for('main.page2'))
