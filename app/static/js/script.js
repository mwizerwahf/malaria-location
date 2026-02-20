function togglePurpose(button) {
    const questionCard = button.closest('.question-card');
    const purposeBox = questionCard.querySelector('.purpose-box');
    
    if (purposeBox.classList.contains('hidden')) {
        purposeBox.classList.remove('hidden');
        button.textContent = 'Hide Purpose';
    } else {
        purposeBox.classList.add('hidden');
        button.textContent = 'Purpose';
    }
}

function saveAnswer(questionId) {
    const questionCard = document.querySelector(`[data-question-id="${questionId}"]`);
    const textarea = questionCard.querySelector('.answer-textarea');
    const statusSpan = questionCard.querySelector('.save-status');
    const questionText = questionCard.querySelector('.question-text').textContent.trim();
    const category = questionCard.getAttribute('data-category');
    const answer = textarea.value.trim();

    if (!answer) {
        statusSpan.textContent = 'Please enter an answer';
        statusSpan.classList.add('error');
        setTimeout(() => {
            statusSpan.textContent = '';
            statusSpan.classList.remove('error');
        }, 3000);
        return;
    }

    // Send answer to backend
    fetch('/save-answer', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            question_id: questionId,
            question_text: questionText,
            category: category,
            answer: answer
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            statusSpan.textContent = '✓ Saved';
            statusSpan.classList.remove('error');
            setTimeout(() => {
                statusSpan.textContent = '';
            }, 2000);
        } else {
            statusSpan.textContent = 'Error saving answer';
            statusSpan.classList.add('error');
            setTimeout(() => {
                statusSpan.textContent = '';
                statusSpan.classList.remove('error');
            }, 3000);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        statusSpan.textContent = 'Error saving answer';
        statusSpan.classList.add('error');
        setTimeout(() => {
            statusSpan.textContent = '';
            statusSpan.classList.remove('error');
        }, 3000);
    });
}

// Load answers on page load
document.addEventListener('DOMContentLoaded', function() {
    const questionCards = document.querySelectorAll('[data-question-id]');
    
    questionCards.forEach(card => {
        const questionId = card.getAttribute('data-question-id');
        const textarea = card.querySelector('.answer-textarea');
        
        // Fetch saved answer from backend
        fetch(`/get-answer/${questionId}`)
            .then(response => response.json())
            .then(data => {
                if (data.success && data.answer) {
                    textarea.value = data.answer;
                }
            })
            .catch(error => console.error('Error loading answer:', error));
    });
});

