# Irregularities Summarizer API

FastAPI service that generates a summarized overview of election irregularities using the OpenAI API.

---

# Requirements

* Docker
* OpenAI API key

---

# Environment Variables

Create a `.env` file in the project root:

```id="gpg3qn"
OPENAI_API_KEY=your_openai_api_key
```

---

# Run the Service

From the project root:

```id="38q2x4"
docker compose up --build
```

The API will start at:

```id="gnp9tu"
http://localhost:8000
```

Interactive API documentation:

```id="i4ik4u"
http://localhost:8000/docs
```

---

# API

## POST `/overview`

Generate a summarized overview from a list of irregularity reports.

### Example Request

```json id="74qad2"
{
  "irregularities": [
    {
      "Timestamp": "2025-11-30T17:03:05.982000",
      "Ime i prezime": "Jasmina Tripković",
      "Grad": "Mionica",
      "Broj biračkog mesta": 1,
      "Koliko je glasača glasalo do sad?": 434,
      "Da li je bilo i koliko glasača koji su glasali bez lične karte ili pasoša i koliko? *Ukoliko su svi glasali sa važećim dokumentom, upišite nulu!": 0,
      "Da li je bilo i koliko glasača koji su glasali umesto nekog drugog protivzakonito? *Ukoliko nije bilo onih koji su glasali umesto drugog protivzakonito, upišite nulu!": 0,
      "Da li je bilo i koliko glasača koji su upisani u birački spisak, a kojima nije dato da glasaju? *Ukoliko nije bilo ovakvih slučajeva, upišite nulu!": 0,
      "Da li ste primetili još neke neregularnosti na izbornom mestu? Ako jeste, napišite koje.": "Pretnje studentkinji od strane birača.",
      "order_id": 1
    }
  ]
}
```

### Example Response

```json id="c99y6x"
{
  "overview": "Summary of key irregularities across polling stations...",
  "references": [
    "1: Mionica, BM 1"
  ]
}
```

---

# Required Fields

Each object in the `irregularities` list must contain the following fields:

| Field                                                                                                                                                                    | Description                                                   |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------- |
| `Grad`                                                                                                                                                                   | Town where the polling station is located                     |
| `Broj biračkog mesta`                                                                                                                                                    | Polling station number                                        |
| `Da li je bilo i koliko glasača koji su glasali bez lične karte ili pasoša i koliko? *Ukoliko su svi glasali sa važećim dokumentom, upišite nulu!`                       | Number of voters who voted without valid ID                   |
| `Da li je bilo i koliko glasača koji su glasali umesto nekog drugog protivzakonito? *Ukoliko nije bilo onih koji su glasali umesto drugog protivzakonito, upišite nulu!` | Number of voters who voted illegally in another person's name |
| `Da li je bilo i koliko glasača koji su upisani u birački spisak, a kojima nije dato da glasaju? *Ukoliko nije bilo ovakvih slučajeva, upišite nulu!`                    | Number of registered voters who were denied the right to vote |
| `Da li ste primetili još neke neregularnosti na izbornom mestu? Ako jeste, napišite koje.`                                                                               | Free text describing other irregularities                     |

---

# Logs

To view logs while the service is running:

```id="x9dq5b"
docker compose logs -f
```

---

# Service Info

```id="0x9q6p"
Port: 8000
Protocol: HTTP
Framework: FastAPI
Containerized: Yes (Docker)
External dependency: OpenAI API
```
