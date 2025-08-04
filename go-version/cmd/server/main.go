package main

import (
	"log"
	"net/http"
	"os"

	"org-hierarchy/internal/application"
	"org-hierarchy/internal/infrastructure"
	"org-hierarchy/internal/interfaces"
)

func main() {
	// Initialize dependencies
	eventStore := infrastructure.NewInMemoryEventStore()
	commandBus := application.NewCommandBus(eventStore)
	queryHandler := application.NewQueryHandler(eventStore)

	// Initialize HTTP server
	httpServer := interfaces.NewHTTPServer(commandBus, queryHandler)

	// Get port from environment or use default
	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}

	log.Printf("Starting server on port %s", port)
	log.Fatal(http.ListenAndServe(":"+port, httpServer.Router()))
}
