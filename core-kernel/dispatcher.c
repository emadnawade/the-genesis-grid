#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef _WIN32
#include <windows.h>
#else
#include <dirent.h>
#include <unistd.h>
#endif

// A real Job Dispatcher written in C
// Constantly polls the "jobs/pending" directory. When a file appears, it uses
// system() to invoke the Python swarm controller to process the JSON.

void process_job(const char* filepath) {
    printf("[DISPATCHER] Found new job: %s\n", filepath);
    
    // Command to execute the Python agent swarm coordinator
    char command[512];
    snprintf(command, sizeof(command), "python agent-swarm/core.py \"%s\"", filepath);
    
    printf("[DISPATCHER] Executing: %s\n", command);
    int status = system(command);
    
    if (status == 0) {
        printf("[DISPATCHER] Job successful. Python agent should have moved it out of pending.\n");
    } else {
        printf("[DISPATCHER] Job failed with exit code %d.\n", status);
    }
}

int main() {
    printf("=========================================\n");
    printf("      THE GENESIS GRID - CORE KERNEL     \n");
    printf("=========================================\n");
    printf("Initializing File-based Job Queue...\n");

    const char* pending_dir = "jobs/pending";

    // Infinite loop acting as a daemon
    printf("Polling directory: %s\n", pending_dir);
    while(1) {
#ifdef _WIN32
        WIN32_FIND_DATA findFileData;
        HANDLE hFind;
        char search_path[256];
        snprintf(search_path, sizeof(search_path), "%s\\*.json", pending_dir);

        hFind = FindFirstFileA(search_path, &findFileData);
        if (hFind != INVALID_HANDLE_VALUE) {
            do {
                if (!(findFileData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY)) {
                    char full_path[512];
                    snprintf(full_path, sizeof(full_path), "%s\\%s", pending_dir, findFileData.cFileName);
                    process_job(full_path);
                    
                    // We sleep briefly to prevent rapid re-execution if the python script failed to move the file
                    Sleep(2000); 
                }
            } while (FindNextFileA(hFind, &findFileData) != 0);
            FindClose(hFind);
        }
        Sleep(5000); // Poll every 5 seconds
#else
        DIR *dir;
        struct dirent *ent;
        if ((dir = opendir(pending_dir)) != NULL) {
            while ((ent = readdir(dir)) != NULL) {
                if (strstr(ent->d_name, ".json") != NULL) {
                    char full_path[512];
                    snprintf(full_path, sizeof(full_path), "%s/%s", pending_dir, ent->d_name);
                    process_job(full_path);
                    sleep(2);
                }
            }
            closedir(dir);
        }
        sleep(5);
#endif
    }
    return 0;
}
