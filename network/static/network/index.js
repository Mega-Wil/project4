document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM fully loaded and parsed.');

    document.querySelectorAll('.js-nav-link').forEach(link => {
        link.addEventListener('click', function() {
            const section = this.id;
            load_page(section);
        })
    })
});

function load_page(section) {

    hideAllViews();
    
    if (section === 'profile-link') {
        showProfile();
    }
    if (section === 'all-posts-link') {
        showAllPosts();
    }
    if (section === 'following-link') {
        showFollowingPosts();
    }

}

function hideAllViews() {
    document.getElementById('all-posts-view').style.display = 'none';
    document.getElementById('profile-view').style.display = 'none';
    document.getElementById('following-view').style.display = 'none';
}

function showProfile() {
    document.getElementById('profile-view').style.display = 'block';
}

function showAllPosts() {
    document.getElementById('all-posts-view').style.display = 'block';
    
    // Fetch posts from Django API
    fetch('/posts/')
        .then(response => response.json())
        .then(posts => {
            displayPosts(posts, 'all-posts-view');
        })
        .catch(error => {
            console.error('Error fetching posts:', error);
        });
}

function showFollowingPosts() {
    document.getElementById('following-view').style.display = 'block';
}

function displayPosts(posts, viewId) {
    const container = document.querySelector(`#${viewId} div`);
    
    if (posts.length === 0) {
        container.innerHTML = '<p>No posts to display.</p>';
        return;
    }
    else {
        // Loop through posts and display them
        posts.forEach(() => {
            const post_element = document.createElement('div');
            post_element.className = 'post-item';

            post_element.innerHTML = `
                // TODO
            `
        })
    }

}