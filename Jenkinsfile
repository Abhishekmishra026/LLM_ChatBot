pipeline {
    agent any
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        
        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }
        
        stage('Run Tests') {
            steps {
                sh 'pytest tests/ -v --cov=src --cov-report=xml'
            }
        }
        
        stage('Generate Report') {
            steps {
                sh 'python run_evaluation.py'
            }
        }
    }
    
    post {
        always {
            junit 'reports/*.xml'
            publishHTML([
                reportDir: 'reports',
                reportFiles: 'report.html',
                reportName: 'QA Report'
            ])
        }
    }
}
