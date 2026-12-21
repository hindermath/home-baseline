// Kleine Sicherheitsprobe in einem Linux-Container.
// A small safety probe inside a Linux container.
package main

import (
	"fmt"
	"os"
	"strings"
	"syscall"
)

func require(ok bool, check string) {
	if !ok {
		fmt.Fprintln(os.Stderr, "Prüfung fehlgeschlagen / failed:", check)
		os.Exit(2)
	}
}

func main() {
	require(os.Getuid() == 65532 && os.Getgid() == 65532, "UID / GID")
	status, err := os.ReadFile("/proc/self/status")
	require(err == nil, "/proc/self/status")
	for _, check := range []string{"NoNewPrivs:\t1\n", "CapEff:\t0000000000000000\n", "CapBnd:\t0000000000000000\n"} {
		require(strings.Contains(string(status), check), check)
	}
	dev, err := os.ReadFile("/proc/net/dev")
	require(err == nil, "/proc/net/dev")
	for _, line := range strings.Split(string(dev), "\n") {
		if name, _, ok := strings.Cut(line, ":"); ok {
			require(strings.TrimSpace(name) == "lo", "Netz / network")
		}
	}
	var fs syscall.Statfs_t
	const readOnly = 1 // Linux ST_RDONLY
	require(syscall.Statfs("/", &fs) == nil && fs.Flags&readOnly != 0, "Nur lesen / read-only")
	fmt.Println("INV-104 OK | UID 65532 | Nur lesen / read-only | Kein externes Netz / no external network")
}
