from flask import Flask, request, jsonify
from flask_cors import CORS
import model as fake_news_model
import re

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/')
def home():
    """Backend Dashboard"""
    html = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Fake News Detection API</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
                min-height: 100vh;
                color: #fff;
                padding: 40px 20px;
            }
            .container {
                max-width: 900px;
                margin: 0 auto;
            }
            h1 {
                text-align: center;
                font-size: 2.5rem;
                margin-bottom: 10px;
                background: linear-gradient(90deg, #00d4ff, #7c3aed);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            .subtitle {
                text-align: center;
                color: #888;
                margin-bottom: 40px;
            }
            .tabs {
                display: flex;
                gap: 10px;
                margin-bottom: 20px;
            }
            .tab {
                padding: 12px 25px;
                background: rgba(255,255,255,0.1);
                border: none;
                border-radius: 8px;
                color: #fff;
                cursor: pointer;
                transition: all 0.3s;
            }
            .tab:hover, .tab.active {
                background: linear-gradient(90deg, #7c3aed, #3b82f6);
            }
            .tab-content {
                display: none;
            }
            .tab-content.active {
                display: block;
            }
            .status-card {
                background: rgba(255,255,255,0.1);
                backdrop-filter: blur(10px);
                border-radius: 16px;
                padding: 30px;
                margin-bottom: 30px;
                border: 1px solid rgba(255,255,255,0.1);
            }
            .status-header {
                display: flex;
                align-items: center;
                gap: 15px;
                margin-bottom: 20px;
            }
            .status-dot {
                width: 16px;
                height: 16px;
                background: #22c55e;
                border-radius: 50%;
                animation: pulse 2s infinite;
            }
            @keyframes pulse {
                0%, 100% { opacity: 1; }
                50% { opacity: 0.5; }
            }
            .status-text { font-size: 1.2rem; }
            .stats-grid {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 20px;
                margin-top: 20px;
            }
            .stat-box {
                background: rgba(0,0,0,0.3);
                padding: 20px;
                border-radius: 10px;
                text-align: center;
            }
            .stat-number {
                font-size: 2rem;
                font-weight: bold;
                background: linear-gradient(90deg, #00d4ff, #7c3aed);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }
            .stat-label { color: #aaa; margin-top: 5px; }
            textarea {
                width: 100%;
                padding: 15px;
                border-radius: 10px;
                border: none;
                background: rgba(0,0,0,0.3);
                color: #fff;
                font-size: 1rem;
                resize: vertical;
                min-height: 100px;
            }
            textarea::placeholder { color: #666; }
            input[type="text"] {
                width: 100%;
                padding: 15px;
                border-radius: 10px;
                border: none;
                background: rgba(0,0,0,0.3);
                color: #fff;
                font-size: 1rem;
            }
            select {
                padding: 15px 40px 15px 20px;
                border-radius: 10px;
                border: 1px solid rgba(255,255,255,0.1);
                background: rgba(0,0,0,0.3);
                color: #fff;
                font-size: 1rem;
                cursor: pointer;
                min-width: 180px;
                appearance: none;
                -webkit-appearance: none;
                -moz-appearance: none;
                background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 12 12'%3E%3Cpath fill='%23ffffff' d='M6 8L1 3h10z'/%3E%3C/svg%3E");
                background-repeat: no-repeat;
                background-position: right 15px center;
            }
            select:hover {
                border-color: rgba(255,255,255,0.3);
            }
            select:focus {
                outline: none;
                border-color: #7c3aed;
            }
            select option {
                background: #1a1a2e;
                color: #fff;
                padding: 10px;
            }
            button {
                margin-top: 15px;
                padding: 12px 30px;
                background: linear-gradient(90deg, #7c3aed, #3b82f6);
                border: none;
                border-radius: 8px;
                color: #fff;
                font-size: 1rem;
                cursor: pointer;
                transition: transform 0.2s, box-shadow 0.2s;
            }
            button:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 20px rgba(124, 58, 237, 0.3);
            }
            button:disabled {
                opacity: 0.5;
                cursor: not-allowed;
                transform: none;
            }
            .btn-success { background: linear-gradient(90deg, #22c55e, #10b981); }
            .btn-danger { background: linear-gradient(90deg, #ef4444, #dc2626); }
            .btn-warning { background: linear-gradient(90deg, #f59e0b, #d97706); }
            .form-group {
                margin-bottom: 20px;
            }
            .form-group label {
                display: block;
                margin-bottom: 8px;
                color: #aaa;
            }
            .form-row {
                display: flex;
                gap: 15px;
                align-items: flex-end;
            }
            .form-row .form-group { flex: 1; margin-bottom: 0; }
            #result, #addResult, #trainResult {
                margin-top: 20px;
                padding: 20px;
                background: rgba(0,0,0,0.3);
                border-radius: 10px;
                display: none;
            }
            .result-fake { border-left: 4px solid #ef4444; }
            .result-real { border-left: 4px solid #22c55e; }
            .result-success { border-left: 4px solid #22c55e; }
            .result-error { border-left: 4px solid #ef4444; }
            .data-list {
                max-height: 300px;
                overflow-y: auto;
                margin-top: 15px;
            }
            .data-item {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 12px 15px;
                background: rgba(0,0,0,0.2);
                border-radius: 8px;
                margin-bottom: 8px;
            }
            .data-item:hover {
                background: rgba(0,0,0,0.4);
            }
            .data-text {
                flex: 1;
                margin-right: 15px;
                font-size: 0.9rem;
                line-height: 1.4;
            }
            .delete-btn {
                padding: 8px 10px;
                background: #ef4444;
                border: none;
                border-radius: 5px;
                color: #fff;
                cursor: pointer;
                font-size: 0.8rem;
                margin-top: 0;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            .delete-btn:hover {
                background: #dc2626;
            }
            .delete-btn svg {
                width: 16px;
                height: 16px;
                fill: currentColor;
            }
            .section-title {
                display: flex;
                align-items: center;
                gap: 10px;
                margin-bottom: 15px;
            }
            .badge {
                padding: 4px 10px;
                border-radius: 20px;
                font-size: 0.8rem;
            }
            .badge-real { background: #22c55e; }
            .badge-fake { background: #ef4444; }
            .two-columns {
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 20px;
            }
            @media (max-width: 768px) {
                .two-columns { grid-template-columns: 1fr; }
                .stats-grid { grid-template-columns: 1fr; }
                .form-row { flex-direction: column; }
            }
            
            /* Custom Modal Styles */
            .modal-overlay {
                position: fixed;
                top: 0;
                left: 0;
                right: 0;
                bottom: 0;
                background: rgba(0, 0, 0, 0.7);
                backdrop-filter: blur(5px);
                display: flex;
                align-items: center;
                justify-content: center;
                z-index: 1000;
                opacity: 0;
                visibility: hidden;
                transition: all 0.3s ease;
            }
            .modal-overlay.active {
                opacity: 1;
                visibility: visible;
            }
            .modal-content {
                background: linear-gradient(135deg, rgba(26, 26, 46, 0.95) 0%, rgba(22, 33, 62, 0.95) 100%);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 20px;
                padding: 30px;
                max-width: 420px;
                width: 90%;
                text-align: center;
                transform: scale(0.8) translateY(-20px);
                transition: all 0.3s ease;
                box-shadow: 0 25px 50px rgba(0, 0, 0, 0.5);
            }
            .modal-overlay.active .modal-content {
                transform: scale(1) translateY(0);
            }
            .modal-icon {
                width: 70px;
                height: 70px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                margin: 0 auto 20px;
            }
            .modal-icon.delete {
                background: linear-gradient(135deg, rgba(239, 68, 68, 0.2) 0%, rgba(220, 38, 38, 0.2) 100%);
                border: 2px solid #ef4444;
            }
            .modal-icon.retrain {
                background: linear-gradient(135deg, rgba(245, 158, 11, 0.2) 0%, rgba(217, 119, 6, 0.2) 100%);
                border: 2px solid #f59e0b;
            }
            .modal-icon svg {
                width: 35px;
                height: 35px;
            }
            .modal-icon.delete svg { fill: #ef4444; }
            .modal-icon.retrain svg { fill: #f59e0b; }
            .modal-title {
                font-size: 1.5rem;
                font-weight: 600;
                margin-bottom: 10px;
            }
            .modal-message {
                color: #aaa;
                margin-bottom: 25px;
                line-height: 1.5;
            }
            .modal-buttons {
                display: flex;
                gap: 12px;
                justify-content: center;
            }
            .modal-btn {
                padding: 12px 28px;
                border: none;
                border-radius: 10px;
                font-size: 1rem;
                font-weight: 500;
                cursor: pointer;
                transition: all 0.2s ease;
            }
            .modal-btn:hover {
                transform: translateY(-2px);
            }
            .modal-btn.cancel {
                background: rgba(255, 255, 255, 0.1);
                color: #fff;
                border: 1px solid rgba(255, 255, 255, 0.2);
            }
            .modal-btn.cancel:hover {
                background: rgba(255, 255, 255, 0.2);
            }
            .modal-btn.confirm-delete {
                background: linear-gradient(90deg, #ef4444, #dc2626);
                color: #fff;
                box-shadow: 0 4px 15px rgba(239, 68, 68, 0.3);
            }
            .modal-btn.confirm-delete:hover {
                box-shadow: 0 6px 20px rgba(239, 68, 68, 0.4);
            }
            .modal-btn.confirm-retrain {
                background: linear-gradient(90deg, #f59e0b, #d97706);
                color: #fff;
                box-shadow: 0 4px 15px rgba(245, 158, 11, 0.3);
            }
            .modal-btn.confirm-retrain:hover {
                box-shadow: 0 6px 20px rgba(245, 158, 11, 0.4);
            }
        </style>
    </head>
    <body>
        <!-- Custom Confirmation Modal -->
        <div id="confirmModal" class="modal-overlay">
            <div class="modal-content">
                <div id="modalIcon" class="modal-icon delete">
                    <svg id="deleteIcon" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                        <path d="M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z"/>
                    </svg>
                    <svg id="retrainIcon" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" style="display:none;">
                        <path d="M12 6V3L8 7l4 4V8c3.31 0 6 2.69 6 6 0 1.01-.25 1.97-.7 2.8l1.46 1.46C19.54 17.03 20 15.57 20 14c0-4.42-3.58-8-8-8zm0 14c-3.31 0-6-2.69-6-6 0-1.01.25-1.97.7-2.8L5.24 9.74C4.46 10.97 4 12.43 4 14c0 4.42 3.58 8 8 8v3l4-4-4-4v3z"/>
                    </svg>
                </div>
                <h3 id="modalTitle" class="modal-title">Delete Item?</h3>
                <p id="modalMessage" class="modal-message">Are you sure you want to delete this item? This action cannot be undone.</p>
                <div class="modal-buttons">
                    <button class="modal-btn cancel" onclick="closeModal()">Cancel</button>
                    <button id="modalConfirmBtn" class="modal-btn confirm-delete" onclick="confirmAction()">Delete</button>
                </div>
            </div>
        </div>
        <div class="container">
            <h1>🔍 Fake News Detection API</h1>
            <p class="subtitle">Machine Learning powered news verification</p>
            
            <div class="tabs">
                <button class="tab active" onclick="showTab('dashboard')">📊 Dashboard</button>
                <button class="tab" onclick="showTab('test')">🧪 Test API</button>
                <button class="tab" onclick="showTab('train')">📚 Training Data</button>
            </div>
            
            <!-- Dashboard Tab -->
            <div id="dashboard" class="tab-content active">
                <div class="status-card">
                    <div class="status-header">
                        <div class="status-dot"></div>
                        <span class="status-text">API Server Running</span>
                    </div>
                    
                    <div class="stats-grid">
                        <div class="stat-box">
                            <div class="stat-number" id="realCount">-</div>
                            <div class="stat-label">Real News Samples</div>
                        </div>
                        <div class="stat-box">
                            <div class="stat-number" id="fakeCount">-</div>
                            <div class="stat-label">Fake News Samples</div>
                        </div>
                        <div class="stat-box">
                            <div class="stat-number" id="totalCount">-</div>
                            <div class="stat-label">Total Training Data</div>
                        </div>
                    </div>
                </div>
                
                <div class="status-card">
                    <h3 style="margin-bottom: 20px;">🔧 Model Actions</h3>
                    <button class="btn-warning" onclick="retrainModel()">🔄 Retrain Model</button>
                    <div id="trainResult"></div>
                </div>
            </div>
            
            <!-- Test API Tab -->
            <div id="test" class="tab-content">
                <div class="status-card">
                    <h3 style="margin-bottom: 15px;">🧪 Test the Prediction API</h3>
                    <textarea id="newsText" placeholder="Paste a news article or headline here to test..."></textarea>
                    <button onclick="testPredict()">Analyze News</button>
                    <div id="result"></div>
                </div>
            </div>
            
            <!-- Training Data Tab -->
            <div id="train" class="tab-content">
                <div class="status-card">
                    <h3 style="margin-bottom: 20px;">➕ Add New Training Data</h3>
                    <div class="form-group">
                        <label>News Text</label>
                        <textarea id="newNewsText" placeholder="Enter a news headline or article..."></textarea>
                    </div>
                    <div class="form-row">
                        <div class="form-group">
                            <label>Label</label>
                            <select id="newsLabel">
                                <option value="REAL">✅ Real News</option>
                                <option value="FAKE">⚠️ Fake News</option>
                            </select>
                        </div>
                        <button class="btn-success" onclick="addTrainingData()">Add to Training Data</button>
                    </div>
                    <div id="addResult"></div>
                </div>
                
                <div class="two-columns">
                    <div class="status-card">
                        <div class="section-title">
                            <h3>Real News</h3>
                            <span class="badge badge-real" id="realBadge">0</span>
                        </div>
                        <div class="data-list" id="realNewsList"></div>
                    </div>
                    
                    <div class="status-card">
                        <div class="section-title">
                            <h3>Fake News</h3>
                            <span class="badge badge-fake" id="fakeBadge">0</span>
                        </div>
                        <div class="data-list" id="fakeNewsList"></div>
                    </div>
                </div>
            </div>
        </div>
        
        <script>
            // Tab switching
            function showTab(tabName) {
                document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
                document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
                document.getElementById(tabName).classList.add('active');
                event.target.classList.add('active');
                
                if (tabName === 'dashboard' || tabName === 'train') {
                    loadStats();
                    if (tabName === 'train') loadTrainingData();
                }
            }
            
            // Load stats
            async function loadStats() {
                try {
                    const response = await fetch('/training-data/stats');
                    const data = await response.json();
                    document.getElementById('realCount').textContent = data.real_count;
                    document.getElementById('fakeCount').textContent = data.fake_count;
                    document.getElementById('totalCount').textContent = data.total;
                    document.getElementById('realBadge').textContent = data.real_count;
                    document.getElementById('fakeBadge').textContent = data.fake_count;
                } catch (err) {
                    console.error('Failed to load stats:', err);
                }
            }
            
            // Store training data globally for safe access
            let trainingDataCache = { real_news: [], fake_news: [] };
            
            // Setup event delegation for delete buttons (call once on page load)
            function setupDeleteHandlers() {
                document.getElementById('realNewsList').addEventListener('click', function(e) {
                    const btn = e.target.closest('.delete-btn');
                    if (btn && btn.dataset.index !== undefined) {
                        e.preventDefault();
                        e.stopPropagation();
                        const index = parseInt(btn.dataset.index);
                        const text = trainingDataCache.real_news[index];
                        if (text) deleteNews(text, 'REAL');
                    }
                });
                
                document.getElementById('fakeNewsList').addEventListener('click', function(e) {
                    const btn = e.target.closest('.delete-btn');
                    if (btn && btn.dataset.index !== undefined) {
                        e.preventDefault();
                        e.stopPropagation();
                        const index = parseInt(btn.dataset.index);
                        const text = trainingDataCache.fake_news[index];
                        if (text) deleteNews(text, 'FAKE');
                    }
                });
            }
            
            // Load training data
            async function loadTrainingData() {
                try {
                    const response = await fetch('/training-data');
                    const data = await response.json();
                    trainingDataCache = data;
                    
                    const realList = document.getElementById('realNewsList');
                    const fakeList = document.getElementById('fakeNewsList');
                    
                    realList.innerHTML = data.real_news.map((text, index) => `
                        <div class="data-item">
                            <span class="data-text">${escapeHtml(text)}</span>
                            <button class="delete-btn" data-index="${index}" title="Delete">
                                <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z"/></svg>
                            </button>
                        </div>
                    `).join('');
                    
                    fakeList.innerHTML = data.fake_news.map((text, index) => `
                        <div class="data-item">
                            <span class="data-text">${escapeHtml(text)}</span>
                            <button class="delete-btn" data-index="${index}" title="Delete">
                                <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path d="M6 19c0 1.1.9 2 2 2h8c1.1 0 2-.9 2-2V7H6v12zM19 4h-3.5l-1-1h-5l-1 1H5v2h14V4z"/></svg>
                            </button>
                        </div>
                    `).join('');
                } catch (err) {
                    console.error('Failed to load training data:', err);
                }
            }
            
            function escapeHtml(text) {
                const div = document.createElement('div');
                div.textContent = text;
                return div.innerHTML;
            }
            
            // Test prediction
            async function testPredict() {
                const text = document.getElementById('newsText').value;
                const resultDiv = document.getElementById('result');
                
                if (!text.trim()) {
                    alert('Please enter some text to analyze');
                    return;
                }
                
                resultDiv.style.display = 'block';
                resultDiv.innerHTML = 'Analyzing...';
                resultDiv.className = '';
                
                try {
                    const response = await fetch('/predict', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ text: text })
                    });
                    const data = await response.json();
                    
                    if (data.error) {
                        resultDiv.innerHTML = `<strong>Error:</strong> ${data.error}`;
                    } else {
                        const isFake = data.is_fake;
                        resultDiv.className = isFake ? 'result-fake' : 'result-real';
                        resultDiv.innerHTML = `
                            <strong>Prediction:</strong> ${data.prediction}<br>
                            <strong>Confidence:</strong> ${data.confidence}%<br>
                            <strong>Verdict:</strong> ${isFake ? '⚠️ This appears to be FAKE news' : '✅ This appears to be REAL news'}
                        `;
                    }
                } catch (err) {
                    resultDiv.innerHTML = `<strong>Error:</strong> ${err.message}`;
                }
            }
            
            // Add training data
            async function addTrainingData() {
                const text = document.getElementById('newNewsText').value;
                const label = document.getElementById('newsLabel').value;
                const resultDiv = document.getElementById('addResult');
                
                if (!text.trim()) {
                    alert('Please enter news text');
                    return;
                }
                
                resultDiv.style.display = 'block';
                resultDiv.innerHTML = 'Adding...';
                
                try {
                    const response = await fetch('/training-data', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ text: text, label: label })
                    });
                    const data = await response.json();
                    
                    if (data.success) {
                        resultDiv.className = 'result-success';
                        resultDiv.innerHTML = `✅ ${data.message}`;
                        document.getElementById('newNewsText').value = '';
                        loadStats();
                        loadTrainingData();
                    } else {
                        resultDiv.className = 'result-error';
                        resultDiv.innerHTML = `❌ ${data.message}`;
                    }
                } catch (err) {
                    resultDiv.className = 'result-error';
                    resultDiv.innerHTML = `<strong>Error:</strong> ${err.message}`;
                }
            }
            // Modal state
            let pendingAction = null;
            let pendingData = null;
            
            // Show modal
            function showModal(type, title, message, actionText) {
                const modal = document.getElementById('confirmModal');
                const icon = document.getElementById('modalIcon');
                const deleteIcon = document.getElementById('deleteIcon');
                const retrainIcon = document.getElementById('retrainIcon');
                const confirmBtn = document.getElementById('modalConfirmBtn');
                
                document.getElementById('modalTitle').textContent = title;
                document.getElementById('modalMessage').textContent = message;
                confirmBtn.textContent = actionText;
                
                if (type === 'delete') {
                    icon.className = 'modal-icon delete';
                    deleteIcon.style.display = 'block';
                    retrainIcon.style.display = 'none';
                    confirmBtn.className = 'modal-btn confirm-delete';
                } else {
                    icon.className = 'modal-icon retrain';
                    deleteIcon.style.display = 'none';
                    retrainIcon.style.display = 'block';
                    confirmBtn.className = 'modal-btn confirm-retrain';
                }
                
                modal.classList.add('active');
            }
            
            // Close modal
            function closeModal() {
                document.getElementById('confirmModal').classList.remove('active');
                pendingAction = null;
                pendingData = null;
            }
            
            // Confirm action
            function confirmAction() {
                // Save pending data before closing modal (which clears it)
                const action = pendingAction;
                const data = pendingData;
                closeModal();
                
                if (action === 'delete' && data) {
                    executeDelete(data.text, data.label);
                } else if (action === 'retrain') {
                    executeRetrain();
                }
            }
            
            // Request delete (shows modal)
            function deleteNews(text, label) {
                pendingAction = 'delete';
                pendingData = { text, label };
                const shortText = text.length > 50 ? text.substring(0, 50) + '...' : text;
                showModal('delete', 'Delete Item?', `Are you sure you want to delete "${shortText}"? This action cannot be undone.`, 'Delete');
            }
            
            // Execute delete
            async function executeDelete(text, label) {
                console.log('Deleting:', text, label);
                
                try {
                    const response = await fetch('/training-data', {
                        method: 'DELETE',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ text: text, label: label })
                    });
                    const data = await response.json();
                    console.log('Delete response:', data);
                    
                    if (data.success) {
                        loadStats();
                        loadTrainingData();
                    } else {
                        alert('Failed to delete: ' + data.message);
                    }
                } catch (err) {
                    console.error('Delete error:', err);
                    alert('Error: ' + err.message);
                }
            }
            // Request retrain (shows modal)
            function retrainModel() {
                pendingAction = 'retrain';
                pendingData = null;
                showModal('retrain', 'Retrain Model?', 'This will retrain the model with all current training data. This may take a moment.', 'Retrain');
            }
            
            // Execute retrain
            async function executeRetrain() {
                const resultDiv = document.getElementById('trainResult');
                console.log('Retraining model...');
                
                resultDiv.style.display = 'block';
                resultDiv.innerHTML = '🔄 Training model... This may take a moment.';
                resultDiv.className = '';
                
                try {
                    const response = await fetch('/retrain', { method: 'POST' });
                    const data = await response.json();
                    console.log('Retrain response:', data);
                    
                    if (data.success) {
                        resultDiv.className = 'result-success';
                        resultDiv.innerHTML = `✅ Model retrained successfully!<br>Accuracy: ${data.accuracy}%`;
                    } else {
                        resultDiv.className = 'result-error';
                        resultDiv.innerHTML = `❌ ${data.error}`;
                    }
                } catch (err) {
                    console.error('Retrain error:', err);
                    resultDiv.className = 'result-error';
                    resultDiv.innerHTML = `<strong>Error:</strong> ${err.message}`;
                }
            }
            
            // Load initial stats and setup handlers
            loadStats();
            setupDeleteHandlers();
        </script>
    </body>
    </html>
    '''
    return html

def preprocess_input(text):
    """Preprocess input text for prediction"""
    # Basic cleaning
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data from request
        data = request.get_json()
        news_text = data.get('text', '')
        
        if not news_text.strip():
            return jsonify({'error': 'No text provided'}), 400
        
        # Preprocess the input
        processed_text = preprocess_input(news_text)
        
        # Vectorize the text
        vectorized_text = fake_news_model.vectorizer.transform([processed_text])
        
        # Make prediction
        prediction = fake_news_model.model.predict(vectorized_text)[0]
        probability = fake_news_model.model.decision_function(vectorized_text)[0]
        
        # Calculate confidence (normalize to 0-100%)
        confidence = min(100, max(0, abs(probability) * 20 + 50))
        
        # Return result
        result = {
            'prediction': prediction,
            'confidence': round(confidence, 2),
            'is_fake': prediction == 'FAKE'
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'})

# Training Data Management Endpoints

@app.route('/training-data', methods=['GET'])
def get_training_data():
    """Get all training data"""
    try:
        data = fake_news_model.get_all_training_data()
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/training-data/stats', methods=['GET'])
def get_training_stats():
    """Get training data statistics"""
    try:
        stats = fake_news_model.get_training_stats()
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/training-data', methods=['POST'])
def add_training_data():
    """Add new training data"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        label = data.get('label', 'REAL').upper()
        
        if not text:
            return jsonify({'success': False, 'message': 'No text provided'}), 400
        
        if label not in ['REAL', 'FAKE']:
            return jsonify({'success': False, 'message': 'Label must be REAL or FAKE'}), 400
        
        success, message = fake_news_model.add_news(text, label)
        return jsonify({'success': success, 'message': message})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/training-data', methods=['DELETE'])
def delete_training_data():
    """Delete training data"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        label = data.get('label', 'REAL').upper()
        
        if not text:
            return jsonify({'success': False, 'message': 'No text provided'}), 400
        
        success, message = fake_news_model.remove_news(text, label)
        return jsonify({'success': success, 'message': message})
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/retrain', methods=['POST'])
def retrain_model():
    """Retrain the model with current training data"""
    try:
        model, vectorizer, accuracy = fake_news_model.train_model(use_saved_data=True)
        
        # Reload the model in memory
        fake_news_model.model = model
        fake_news_model.vectorizer = vectorizer
        
        return jsonify({
            'success': True,
            'message': 'Model retrained successfully',
            'accuracy': accuracy
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)