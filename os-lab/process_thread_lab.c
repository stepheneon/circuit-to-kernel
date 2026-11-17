#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

#define WORKER_COUNT 2
#define INCREMENTS_PER_WORKER 10000

static pthread_mutex_t counter_lock = PTHREAD_MUTEX_INITIALIZER;
static long counter = 0;
static int thread_error = 1;

/* The mutex protects the complete counter read-modify-write operation. */
static void *increment_counter(void *unused)
{
    (void)unused;
    for (int iteration = 0; iteration < INCREMENTS_PER_WORKER; ++iteration) {
        if (pthread_mutex_lock(&counter_lock) != 0) {
            return &thread_error;
        }
        ++counter;
        if (pthread_mutex_unlock(&counter_lock) != 0) {
            return &thread_error;
        }
    }
    return NULL;
}

static int wait_for_child(pid_t child)
{
    int status = 0;
    pid_t waited;
    do {
        waited = waitpid(child, &status, 0);
    } while (waited == -1 && errno == EINTR);

    if (waited == -1 || !WIFEXITED(status) || WEXITSTATUS(status) != 0) {
        fprintf(stderr, "child process did not exit successfully\n");
        return 1;
    }
    return 0;
}

int main(void)
{
    const pid_t child = fork();
    if (child < 0) {
        perror("fork");
        return 1;
    }
    if (child == 0) {
        printf("child pid=%ld parent=%ld\n", (long)getpid(), (long)getppid());
        return 0;
    }
    if (wait_for_child(child) != 0) {
        return 1;
    }

    pthread_t workers[WORKER_COUNT];
    int created = 0;
    int failed = 0;

    for (int index = 0; index < WORKER_COUNT; ++index) {
        const int error = pthread_create(&workers[index], NULL,
                                         increment_counter, NULL);
        if (error != 0) {
            fprintf(stderr, "pthread_create: %s\n", strerror(error));
            failed = 1;
            break;
        }
        ++created;
    }

    for (int index = 0; index < created; ++index) {
        void *status = NULL;
        if (pthread_join(workers[index], &status) != 0 || status != NULL) {
            failed = 1;
        }
    }
    if (pthread_mutex_destroy(&counter_lock) != 0) {
        failed = 1;
    }

    const long expected = (long)WORKER_COUNT * INCREMENTS_PER_WORKER;
    printf("counter=%ld (expected %ld)\n", counter, expected);
    return failed || counter != expected ? 1 : 0;
}
