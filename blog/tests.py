from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Article, Category


class BlogTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username="user1", password="pass12345")
        self.user2 = User.objects.create_user(username="user2", password="pass12345")
        self.category = Category.objects.create(name="生活")

        self.published = Article.objects.create(
            title="已发布文章",
            body="这是已发布正文",
            author=self.user1,
            category=self.category,
            status="published",
        )
        self.draft = Article.objects.create(
            title="草稿文章",
            body="这是草稿正文",
            author=self.user1,
            category=self.category,
            status="draft",
        )

    def test_home_only_shows_published(self):
        response = self.client.get(reverse("blog:article_list"))
        self.assertContains(response, "已发布文章")
        self.assertNotContains(response, "草稿文章")

    def test_draft_detail_hidden_from_other_user(self):
        self.client.force_login(self.user2)
        response = self.client.get(reverse("blog:article_detail", args=[self.draft.pk]))
        self.assertEqual(response.status_code, 404)

    def test_draft_detail_visible_to_author(self):
        self.client.force_login(self.user1)
        response = self.client.get(reverse("blog:article_detail", args=[self.draft.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "草稿文章")

    def test_anonymous_cannot_create(self):
        response = self.client.get(reverse("blog:article_create"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response.url)

    def test_logged_in_can_create_article(self):
        self.client.force_login(self.user1)
        response = self.client.post(
            reverse("blog:article_create"),
            {
                "title": "新文章",
                "body": "新正文",
                "category": self.category.pk,
                "status": "published",
                "published_at": "",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Article.objects.filter(title="新文章").exists())

    def test_non_author_cannot_edit(self):
        self.client.force_login(self.user2)
        response = self.client.get(reverse("blog:article_edit", args=[self.published.pk]))
        self.assertEqual(response.status_code, 404)

    def test_author_can_edit(self):
        self.client.force_login(self.user1)
        response = self.client.get(reverse("blog:article_edit", args=[self.published.pk]))
        self.assertEqual(response.status_code, 200)

    def test_non_author_cannot_delete(self):
        self.client.force_login(self.user2)
        response = self.client.post(reverse("blog:article_delete", args=[self.published.pk]))
        self.assertEqual(response.status_code, 404)
        self.assertTrue(Article.objects.filter(pk=self.published.pk).exists())

    def test_search_filters_articles(self):
        response = self.client.get(reverse("blog:article_list"), {"q": "已发布"})
        self.assertContains(response, "已发布文章")
        self.assertNotContains(response, "草稿文章")

    def test_pagination_six_articles_two_pages(self):
        for i in range(5):
            Article.objects.create(
                title=f"分页文章{i}",
                body="正文",
                author=self.user1,
                status="published",
            )
        response = self.client.get(reverse("blog:article_list"))
        self.assertEqual(response.context["page_obj"].paginator.num_pages, 2)

    def test_register_creates_user_and_logs_in(self):
        response = self.client.post(
            reverse("blog:register"),
            {
                "username": "newuser",
                "password1": "ComplexPass123!",
                "password2": "ComplexPass123!",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="newuser").exists())