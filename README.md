# Data Flow Architecture

This document outlines the data pipeline and architecture for processing, storing, and serving astronomical spectra data.

## System Diagram

```mermaid
flowchart LR
    %% Input & Ingestion
    Input["Spectra<br/>(Raw Input)"] --> Indexer["Indexer"]

    %% Storage Layer (Consolidated DB + Disk)
    Indexer --> DB
    subgraph Storage ["Storage (Almacenamiento)"]
        subgraph DB ["Consolidated Database Process"]
            Stars["Stars<br/>(name, coordinates, etc.)"] -- "1 to N" --> SpectraDB["Spectra<br/>(telescope, date, etc.)"]
        end
        Disk["Disk<br/>(Original FITS files)"]
    end
    DB --> Disk

    %% Processing Layer
    subgraph Processing ["Processing (Procesamiento)"]
        API["API<br/>(FastAPI)"]
        Worker["Worker<br/>(zip + calculations)"]
        Note["Secondary process:<br/>Used only on download"]

        API --> Worker
        Worker -.-> Note
    end

    %% Connections to Processing & Frontend
    DB --> API
    Disk --> API
    API --> Page["Web Page"]
```

## Pipeline Breakdown

### 1. Ingestion

- **Spectra:** The initial raw astronomical spectra entering the system.
- **Indexer:** Processes and extracts metadata from the incoming spectra to organize them for storage.

### 2. Storage (`Almacenamiento`)

The storage layer is divided into a consolidated relational database process and raw file storage on disk:

- **Consolidated Database Process:**
  - **Stars:** Stores stellar metadata _(name, coordinates, etc.)_.
  - **Spectra:** Stores observation metadata _(telescope, date, etc.)_.
  - **Relationship:** One-to-Many (`1 to N`), where a single star can be associated with multiple spectra.
- **Disk Storage:** Stores the original `.fits` files referenced by the database.

### 3. Processing (`Procesamiento`)

- **API (FastAPI):** The main backend service that queries metadata from the consolidated database and retrieves files from the disk storage.
- **Worker:** Handles resource-intensive tasks such as file compression (`zip`) and on-the-fly calculations.
  - _Note:_ This is a secondary process used exclusively when a user requests a download.

### 4. Presentation

- **Web Page:** The frontend interface that interacts with the API to display spectra data and provide download links to users.

