erDiagram
    users {
        SERIAL id PK
        VARCHAR username UK "NOT NULL"
        VARCHAR email UK "NOT NULL"
        VARCHAR password_hash "NOT NULL"
        VARCHAR first_name
        VARCHAR last_name
        TEXT bio
        VARCHAR avatar_url
        BOOLEAN is_active
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }

    categories {
        SERIAL id PK
        VARCHAR name UK "NOT NULL"
        TEXT description
        VARCHAR color
        TIMESTAMP created_at
    }

    posts {
        SERIAL id PK
        VARCHAR title "NOT NULL"
        TEXT content "NOT NULL"
        TEXT excerpt
        VARCHAR slug UK "NOT NULL"
        INTEGER author_id FK "NOT NULL"
        VARCHAR status
        VARCHAR featured_image_url
        INTEGER read_time_minutes
        TIMESTAMP created_at
        TIMESTAMP updated_at
        TIMESTAMP published_at
    }

    post_categories {
        INTEGER post_id FK "NOT NULL"
        INTEGER category_id FK "NOT NULL"
        TIMESTAMP created_at
    }

    user_favorites {
        SERIAL id PK
        INTEGER user_id FK "NOT NULL"
        INTEGER post_id FK "NOT NULL"
        TIMESTAMP created_at
    }

    comments {
        SERIAL id PK
        TEXT content "NOT NULL"
        INTEGER author_id FK "NOT NULL"
        INTEGER post_id FK "NOT NULL"
        INTEGER parent_comment_id FK
        BOOLEAN is_edited
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }

    subscriptions {
        SERIAL id PK
        INTEGER subscriber_id FK "NOT NULL"
        INTEGER target_user_id FK "NOT NULL"
        TIMESTAMP created_at
    }

    users ||--o{ posts : "author"
    users ||--o{ comments : "author"
    users ||--o{ user_favorites : "saves"
    users ||--o{ subscriptions : "subscriber"
    users ||--o{ subscriptions : "target"
    posts ||--o{ comments : "receives"
    posts ||--o{ user_favorites : "saved_in"
    posts }o--|| post_categories : "categorized"
    categories }o--|| post_categories : "categorizes"
    comments }o--|| comments : "replies_to"