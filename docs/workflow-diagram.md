
```mermaid
flowchart TD
    A[main branch] --> B[Create feature branch]
    B --> C[Develop CSV Validator]
    C --> D[Run Unit Tests]
    D --> E{Tests Passed?}
    E -->|No| C
    E -->|Yes| F[Pull Request to main]
    F --> G[Code Review and CI Checks]
    G --> H{Approved?}
    H -->|No| C
    H -->|Yes| I[Merge into main]
    I --> J[Create Release Branch]
    J --> K[Release Validation]
    K --> L[Create Version Tag]
```



- `main`: Stable integration branch.
- `feature/*`: New feature development.
- `release/*`: Release preparation.



Before merging, automated tests and CSV validation must pass.



A release is prepared from validated code and identified using a version tag.
