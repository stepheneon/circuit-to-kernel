#include <pthread.h>
#include <stdio.h>
#include <string.h>

/* All threads acquire resource A before B, eliminating circular lock wait. */
static pthread_mutex_t resource_a = PTHREAD_MUTEX_INITIALIZER;
static pthread_mutex_t resource_b = PTHREAD_MUTEX_INITIALIZER;
static int thread_error = 1;

static void *use_resources(void *unused)
{
    (void)unused;
    if (pthread_mutex_lock(&resource_a) != 0) {
        return &thread_error;
    }
    if (pthread_mutex_lock(&resource_b) != 0) {
        pthread_mutex_unlock(&resource_a);
        return &thread_error;
    }

    const int release_b = pthread_mutex_unlock(&resource_b);
    const int release_a = pthread_mutex_unlock(&resource_a);
    return (release_a == 0 && release_b == 0) ? NULL : &thread_error;
}

int main(void)
{
    pthread_t workers[2];
    int created = 0;
    int failed = 0;

    for (int index = 0; index < 2; ++index) {
        const int error = pthread_create(&workers[index], NULL,
                                         use_resources, NULL);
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

    if (pthread_mutex_destroy(&resource_a) != 0 ||
        pthread_mutex_destroy(&resource_b) != 0) {
        failed = 1;
    }
    if (failed) {
        return 1;
    }

    puts("deadlock avoidance PASS");
    return 0;
}
