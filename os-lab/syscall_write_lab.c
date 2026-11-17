#include <errno.h>
#include <stddef.h>
#include <string.h>
#include <unistd.h>

/* write(2) crosses the user/kernel boundary; partial writes must be retried. */
int main(void)
{
    const char message[] = "syscall write lab\n";
    const size_t total = strlen(message);
    size_t sent = 0;

    while (sent < total) {
        const ssize_t written = write(STDOUT_FILENO,
                                      message + sent, total - sent);
        if (written < 0 && errno == EINTR) {
            continue;
        }
        if (written <= 0) {
            return 1;
        }
        sent += (size_t)written;
    }
    return 0;
}
