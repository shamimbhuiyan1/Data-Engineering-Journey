{%set flim_title='Inception'%}

select * from {{ref('flims')}}
where title = '{{flim_title}}'