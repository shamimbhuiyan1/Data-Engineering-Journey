with flims_with ratings as(
    select film_id, title,release_year, rating,price,user_rating,
    case
        when user_rating >= 4.5 then 'Excellent'
        when user_rating >= 4.0 then 'Good'
        when user_rating >= 3.0 then 'Average'
        else 'Poor'
    end as rating_category
    from {{ref(flims)}}
)

flims_with_ratings as (
    select
    f.flim_id,
    f.title,
    string_agg(a.actor_name, ', ') as actors,
    from{{ref('flims')}} f
    left join {{ref('film_actors')}} fa on f.flim_id = fa.flim_id
    left join {{ref('actors')}} a on fa.actor_id = a.actor_id
    group by f.flim_id, f.title
)