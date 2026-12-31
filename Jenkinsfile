pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('Build') {
            steps {
                sh '''
                    mkdir -p dist
                    tar -czf dist/chamdiem-${BUILD_NUMBER}.tar.gz *.html *.js vendor vercel.json
                '''
            }
        }
        stage('Test') {
            steps {
                sh 'python3 -m unittest -v test_site'
            }
        }
        stage('Luu artifact') {
            steps {
                archiveArtifacts artifacts: "dist/chamdiem-${env.BUILD_NUMBER}.tar.gz", fingerprint: true
            }
        }
    }

    post {
        success { echo 'CI THANH CONG' }
        failure { echo 'CI THAT BAI - xem log stage bi do' }
    }
}
