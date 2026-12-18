
pipeline {

    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout from GitHub') {
            steps {
                echo 'Checking out API automation project'
                checkout scm
            }
        }

        stage('Verify Python') {
            steps {
                bat 'python --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing Python dependencies'

                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Execute API Automation Tests') {
            steps {
                echo 'Running API automation tests'

                bat 'if not exist reports mkdir reports'

                bat 'python -m pytest -v --html=reports/api-test-report.html --self-contained-html --junitxml=reports/junit-results.xml'
            }
        }
    }

    post {

        always {
            echo 'Publishing test results'

            junit allowEmptyResults: true,
                  testResults: 'reports/junit-results.xml'

            archiveArtifacts artifacts: 'reports/api-test-report.html',
                             allowEmptyArchive: true
        }

        success {
            echo 'API Automation Pipeline Completed Successfully!'
        }

        failure {
            echo 'API Automation Pipeline Failed. Check the logs.'
        }
    }
}
