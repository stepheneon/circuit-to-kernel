#define _POSIX_C_SOURCE 200809L

#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

/* Exercise a real file descriptor without retaining an output file. */
int main(void)
{
    char path[] = "/tmp/ctk_file_descriptor_XXXXXX";
    const int descriptor = mkstemp(path);
    if (descriptor < 0) {
        perror("mkstemp");
        return 1;
    }

    /* Unlink immediately: the kernel frees the file after close(). */
    if (unlink(path) != 0) {
        perror("unlink");
        close(descriptor);
        return 1;
    }

    const char message[] = "file descriptor write\n";
    size_t sent = 0;
    while (sent < sizeof(message) - 1) {
        const ssize_t bytes = write(descriptor,
                                    message + sent,
                                    sizeof(message) - 1 - sent);
        if (bytes < 0 && errno == EINTR) {
            continue;
        }
        if (bytes <= 0) {
            perror("write");
            close(descriptor);
            return 1;
        }
        sent += (size_t)bytes;
    }

    printf("fd=%d\n", descriptor);
    if (close(descriptor) != 0) {
        perror("close");
        return 1;
    }
    return 0;
}
