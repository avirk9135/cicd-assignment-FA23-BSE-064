// CI/CD pipeline for cicd-assignment-FA23-BSE-064
// Checkout -> Package (docker build) -> Start Staging -> Test (Selenium Docker agent) -> Deploy
// Deploy runs only when every Selenium test passes.
pipeline {
    agent any

    options {
        timestamps()
        buildDiscarder(logRotator(numToKeepStr: '20'))
    }

    triggers {
        githubPush()   // started by the GitHub webhook
    }

    environment {
        WEB_IMAGE  = 'cicd-web'
        TEST_IMAGE = 'cicd-test-agent'
        NETWORK    = 'cicd-net'
        STAGING    = 'web-staging'   // staging container, port 8081
        PROD       = 'web-prod'      // live site, port 80
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'git log -1 --format="Commit %h by %an: %s"'
            }
        }

        stage('Package') {
            steps {
                sh '''
                    docker build -t $WEB_IMAGE:$BUILD_NUMBER -t $WEB_IMAGE:latest .
                    docker build -t $TEST_IMAGE:latest tests
                '''
            }
        }

        stage('Start Staging') {
            steps {
                sh '''
                    docker network inspect $NETWORK >/dev/null 2>&1 || docker network create $NETWORK
                    docker rm -f $STAGING >/dev/null 2>&1 || true
                    docker run -d --name $STAGING --network $NETWORK -p 8081:80 $WEB_IMAGE:$BUILD_NUMBER
                    for i in $(seq 1 20); do
                        curl -sf http://localhost:8081 >/dev/null && break
                        sleep 1
                    done
                    echo "Staging is up on port 8081"
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    rm -rf reports && mkdir -p reports
                    docker run --rm --network $NETWORK \
                        --user $(id -u):$(id -g) -e HOME=/tmp \
                        -e SITE_URL=http://$STAGING \
                        -v "$WORKSPACE/reports:/tests/reports" \
                        $TEST_IMAGE:latest \
                        pytest -v -p no:cacheprovider test_site.py --junitxml=reports/results.xml
                '''
            }
            post {
                always {
                    junit 'reports/results.xml'
                    archiveArtifacts artifacts: 'reports/*.png', allowEmptyArchive: true
                }
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f $PROD >/dev/null 2>&1 || true
                    docker run -d --name $PROD --restart unless-stopped -p 80:80 $WEB_IMAGE:$BUILD_NUMBER
                    sleep 2
                    curl -s http://localhost:80 | grep -o "<title>.*</title>"
                    echo "Deployed build $BUILD_NUMBER to the live site on port 80"
                '''
            }
        }
    }

    post {
        always {
            sh 'docker rm -f $STAGING >/dev/null 2>&1 || true'
        }
        success {
            echo 'All Selenium tests passed: the new version is live.'
        }
        failure {
            echo 'Pipeline failed: Deploy was skipped, the live site was not changed.'
        }
    }
}
