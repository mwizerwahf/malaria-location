from flask import Flask, render_template, request, jsonify
import os
from datetime import datetime

app = Flask(__name__, template_folder='app/templates', static_folder='app/static')

# Create answers directory if it doesn't exist
ANSWERS_DIR = 'answers'
if not os.path.exists(ANSWERS_DIR):
    os.makedirs(ANSWERS_DIR)

# Questions dictionary - easy to update
# QUESTIONS_1 = {
#     'Strategic Intent': [
#         {
#             'id': 1,
#             'text': "When a malaria alert comes in, what is the immediate 'boots-on-the-ground' action—sending an ambulance, a mobile clinic, or just updating a map?",
#             'purpose': 'Response protocol and urgency.'
#         },
#         {
#             'id': 2,
#             'text': 'Is this system intended to trigger a direct delivery of supplies (like bed nets or medication) to the individual sender?',
#             'purpose': 'Resource allocation and logistical requirements.'
#         },
#         {
#             'id': 3,
#             'text': "Are we trying to identify specific households for treatment, or are we looking to visualize broader 'hotspots' for regional intervention?",
#             'purpose': 'Outbreak mapping vs. individual patient care.'
#         }
#     ],
#     'Accuracy & Precision': [
#         {
#             'id': 4,
#             'text': 'In a rural or remote setting, is it sufficient to know the sender\'s general village/sector, or must we pinpoint their exact physical coordinates?',
#             'purpose': 'Defining the required granularity of data.'
#         },
#         {
#             'id': 5,
#             'text': 'If the system identifies a sender within a 1–3 kilometer radius (the range of a cell tower), would that be precise enough for your intervention teams to find them?',
#             'purpose': 'Establishing the acceptable margin of error for non-GPS devices.'
#         }
#     ],
#     'The Human Element (The Senders)': [
#         {
#             'id': 6,
#             'text': 'Will the messages be sent by trained Community Health Workers (CHWs) who follow a manual, or by any citizen who feels ill?',
#             'purpose': 'Determining user profile and data reliability.'
#         },
#         {
#             'id': 7,
#             'text': "Is there an existing training program in place where we could teach senders to include a specific 'Location Code' in their SMS?",
#             'purpose': 'Assessing the feasibility of manual location reporting.'
#         },
#         {
#             'id': 8,
#             'text': 'What is the primary incentive for the sender to share their location—is it for a personal medical response or for a national survey?',
#             'purpose': 'Understanding user motivation and "opt-in" requirements.'
#         }
#     ],
#     'Data & Integration': [
#         {
#             'id': 9,
#             'text': 'Once the location is captured, which specific departments or external partners will need access to this real-time map?',
#             'purpose': 'Data privacy, security, and access control.'
#         },
#         {
#             'id': 10,
#             'text': 'Does this location data need to automatically sync with existing national health platforms like DHIS2, or will it live in a standalone dashboard?',
#             'purpose': 'System compatibility and technical integration.'
#         }
#     ]
# }
QUESTIONS = {
    'The Big Picture': [
        {
            'id': 1,
            'text': 'Can you describe exactly what happens from the moment someone sends an SMS to the moment a Ministry official takes action?',
            'purpose': 'Getting a clear, non-technical walkthrough of the system'
        },
        {
            'id': 2,
            'text': 'Once the system "knows" where a patient is, what is the very first thing your team will do with that information?',
            'purpose': 'Understanding how the received data will be used'
        }
    ],
    'The People & Their Phones': [
        {
            'id': 3,
            'text': 'What kind of mobile phones do the people in the field actually have in their pockets right now?',
            'purpose': 'Confirming supported devices (Basic vs. Smart)'
        },
        {
            'id': 4,
            'text': 'Do we expect the users to be trained on how to type a specific report, or should it be as simple as sending a normal text message?',
            'purpose': 'Deciding if we need a strict message format'
        }
    ],
    'The Information Needed': [
        {
            'id': 5,
            'text': 'What are the three most important pieces of information that must be in every single text message (e.g., age, symptoms, village)?',
            'purpose': 'Identifying the required message content'
        },
        {
            'id': 6,
            'text': 'Does the system need to automatically "talk back" to the sender to tell them their report was received or what to do next?',
            'purpose': 'Designing the response the sender receives'
        }
    ],
    'The Ministry Dashboard': [
        {
            'id': 7,
            'text': 'How do you want your staff to see these alerts—on a map, in a list like an email inbox, or as a notification on their own phones?',
            'purpose': 'Visualizing how they will receive and view messages'
        },
        {
            'id': 8,
            'text': 'Do you need a way to "check off" or close a case once it has been handled by a doctor or a team?',
            'purpose': 'Understanding the workflow after receiving the message'
        }
    ],
    'Reliability & Success': [
        {
            'id': 9,
            'text': 'If two people send a report at the exact same time, how should the system decide which one the Ministry sees first?',
            'purpose': 'Setting rules for message priority'
        },
        {
            'id': 10,
            'text': 'At the end of the month, what kind of report do you need to show your superiors to prove the system is working?',
            'purpose': 'Defining what data the system must save and summarize'
        }
    ],
    'Message Delivery Method': [
        {
            'id': 11,
            'text': 'Should the message be a standard SMS that stays in their inbox, or a "System Message" (mobile app message) within the app?',
            'purpose': 'Choosing between SMS or a System Message.'
        },
        {
            'id': 12,
            'text': 'Would it be helpful to send reply for immediate attention and a standard SMS so they have the information saved for later?',
            'purpose': 'Determining if a dual-notification approach is better for ensuring the patient doesn’t forget the instructions.'
        }
    ]
}
@app.route('/')
def index():
    return render_template('index.html', questions=QUESTIONS)

@app.route('/save-answer', methods=['POST'])
def save_answer():
    data = request.json
    question_id = data.get('question_id')
    answer = data.get('answer', '')
    question_text = data.get('question_text', '')
    category = data.get('category', '')
    
    # Create markdown filename from question ID
    filename = os.path.join(ANSWERS_DIR, f'question_{question_id}.md')
    
    # Create markdown content for this answer
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    try:
        # Check if file exists
        file_exists = os.path.exists(filename)
        
        if not file_exists:
            # Create header for new file
            header = f"""# Question {question_id}

**Category:** {category}

**Question:** {question_text}

---

"""
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(header)
        
        # Append new answer
        answer_entry = f"""## Answer

{answer}

**Submitted at:** {timestamp}

---

"""
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(answer_entry)
        
        return jsonify({'success': True, 'message': 'Answer saved successfully', 'file': filename})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/get-answer/<int:question_id>', methods=['GET'])
def get_answer(question_id):
    filename = os.path.join(ANSWERS_DIR, f'question_{question_id}.md')
    
    try:
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract the most recent answer (last one in the file)
            # Split by "## Answer" and get the last answer
            answers = content.split('## Answer')
            if len(answers) > 1:
                # Get the last answer (most recent)
                last_answer = answers[-1].split('---')[0].strip()
                return jsonify({'success': True, 'answer': last_answer})
            return jsonify({'success': True, 'answer': ''})
        return jsonify({'success': True, 'answer': ''})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)
