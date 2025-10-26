erDiagram
    users {
        integer id PK
        varchar username UK
        varchar email UK
        varchar password_hash
        varchar first_name
        varchar last_name
        text bio
        varchar avatar_url
        boolean is_active
        boolean is_verified
        timestamp created_at
        timestamp updated_at
    }

    categories {
        integer id PK
        varchar name UK
        text description
        varchar color
        timestamp created_at
    }

    posts {
        integer id PK
        varchar title
        text content
        text excerpt
        varchar slug UK
        integer author_id FK
        varchar status
        varchar featured_image
        integer read_time_minutes
        timestamp created_at
        timestamp updated_at
        timestamp published_at
    }

    post_categories {
        integer post_id FK
        integer category_id FK
        timestamp created_at
    }

    user_favorites {
        integer id PK
        integer user_id FK
        integer post_id FK
        timestamp created_at
    }

    comments {
        integer id PK
        text content
        integer author_id FK
        integer post_id FK
        integer parent_comment_id FK
        boolean is_edited
        timestamp created_at
        timestamp updated_at
    }

    user_subscriptions {
        integer id PK
        integer subscriber_id FK
        integer target_user_id FK
        timestamp created_at
    }

    users ||--o{ posts : author
    users ||--o{ comments : author
    users ||--o{ user_favorites : saves
    users ||--o{ user_subscriptions : subscribes_to
    posts }o--|| users : authored_by
    posts }o--o{ categories : tagged_with
    posts ||--o{ comments : has
    posts ||--o{ user_favorites : saved_in
    categories }o--o{ posts : tag
    comments }o--o{ comments : replies_to
    user_subscriptions }|--|| users : subscriber
    user_subscriptions }|--|| users : target
