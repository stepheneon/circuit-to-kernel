#include <pthread.h>
#include <stdio.h>
#include <string.h>

#define THREAD_COUNT 4
#define INCREMENTS_PER_THREAD 50000

static long counter = 0;
static pthread_mutex_t counter_lock = PTHREAD_MUTEX_INITIALIZER;
static int thread_error = 1;

/* The mutex makes each read-modify-write of counter indivisible to peers. */
static void *increment_counter(void *unused)
{
    (void)unused;

    for (int index = 0; index < INCREMENTS_PER_THREAD; ++index) {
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

int main(void)
{
    pthread_t threads[THREAD_COUNT];
    int created = 0;
    int failed = 0;

    for (int index = 0; index < THREAD_COUNT; ++index) {
        const int error = pthread_create(&threads[index], NULL,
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
        const int error = pthread_join(threads[index], &status);
        if (error != 0 || status != NULL) {
            failed = 1;
        }
    }

    if (pthread_mutex_destroy(&counter_lock) != 0) {
        failed = 1;
    }

    const long expected = (long)THREAD_COUNT * INCREMENTS_PER_THREAD;
    printf("counter=%ld expected=%ld\n", counter, expected);
    return failed || counter != expected ? 1 : 0;
}
