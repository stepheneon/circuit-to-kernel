#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <stdio.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void)
{
    const pid_t child = fork();
    if (child < 0) {
        perror("fork");
        return 1;
    }

    if (child == 0) {
        printf("child pid=%ld parent=%ld\n", (long)getpid(), (long)getppid());
        return 7;
    }

    int status = 0;
    pid_t waited;
    do {
        waited = waitpid(child, &status, 0);
    } while (waited == -1 && errno == EINTR);

    if (waited == -1 || !WIFEXITED(status)) {
        perror("waitpid");
        return 1;
    }

    printf("parent pid=%ld child_exit=%d\n",
           (long)getpid(), WEXITSTATUS(status));
    return WEXITSTATUS(status) == 7 ? 0 : 1;
}
