package infrastructure

import (
	"sync"
	"time"

	"org-hierarchy/internal/domain"
)

// InMemoryEventStore implements an in-memory event store
type InMemoryEventStore struct {
	events []domain.EmployeeEvent
	mutex  sync.RWMutex
}

// NewInMemoryEventStore creates a new in-memory event store
func NewInMemoryEventStore() *InMemoryEventStore {
	return &InMemoryEventStore{
		events: make([]domain.EmployeeEvent, 0),
	}
}

// AppendEvent adds an event to the store
func (s *InMemoryEventStore) AppendEvent(event domain.EmployeeEvent) error {
	s.mutex.Lock()
	defer s.mutex.Unlock()

	event.Timestamp = time.Now()
	s.events = append(s.events, event)
	return nil
}

// GetEvents returns all events
func (s *InMemoryEventStore) GetEvents() []domain.EmployeeEvent {
	s.mutex.RLock()
	defer s.mutex.RUnlock()

	events := make([]domain.EmployeeEvent, len(s.events))
	copy(events, s.events)
	return events
}

// GetEventsByEmployeeID returns events for a specific employee
func (s *InMemoryEventStore) GetEventsByEmployeeID(employeeID int) []domain.EmployeeEvent {
	s.mutex.RLock()
	defer s.mutex.RUnlock()

	var result []domain.EmployeeEvent
	for _, event := range s.events {
		if event.EmployeeID == employeeID {
			result = append(result, event)
		}
	}
	return result
}

// GetEventsSince returns events since a specific time
func (s *InMemoryEventStore) GetEventsSince(since time.Time) []domain.EmployeeEvent {
	s.mutex.RLock()
	defer s.mutex.RUnlock()

	var result []domain.EmployeeEvent
	for _, event := range s.events {
		if event.Timestamp.After(since) {
			result = append(result, event)
		}
	}
	return result
}
